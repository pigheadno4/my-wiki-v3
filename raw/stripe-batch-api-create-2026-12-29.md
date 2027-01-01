<!-- Source URL: https://docs.stripe.com/batch-api/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Running a batch job

Create, upload, monitor, and download results for a batch job.

For the complete API reference, including all available parameters and response fields, see the [Batch Jobs API reference](https://docs.stripe.com/api/v2/core/batch-jobs.md?api-version=preview).

To process a batch job, follow these steps:

1. [Create a batch job](https://docs.stripe.com/batch-api/create.md#create-a-batch-job) and specify the target API endpoint.
2. [Upload the input file](https://docs.stripe.com/batch-api/create.md#upload-the-input-file) with your batch requests.
3. [Monitor job status](https://docs.stripe.com/batch-api/create.md#monitor-job-status) through webhooks or polling.
4. [Download the results](https://docs.stripe.com/batch-api/create.md#download-the-results).

## Create a batch job

To start, create a batch job by sending a `POST` request to `/v2/core/batch_jobs`. The `Stripe-Version` header on this request sets the default API version for input requests. You can [override the version for individual requests](https://docs.stripe.com/batch-api/create.md#api-versions).

Specify the target endpoint and any processing options:

```curl
curl -X POST https://api.stripe.com/v2/core/batch_jobs \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "endpoint": {
        "path": "/v1/subscriptions/:id/migrate",
        "http_method": "post"
    },
    "skip_validation": false
  }'
```

Send the request body as JSON (`Content-Type: application/json`). This returns a batch job object with a `ready_for_upload` status. The upload URL and its expiration time are in the `status_details` field:

```json
{
  "id": "batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz",
  "object": "v2.core.batch_job",
  "created": "2026-03-09T20:55:31.000Z",
  "skip_validation": false,
  "status": "ready_for_upload",
  "status_details": {
    "ready_for_upload": {
      "upload_url": {
        "expires_at": "2026-03-09T21:00:31.000Z",
        "url": "https://stripeusercontent.com/files/upload/..."
      }
    }
  }
}
```

The contents of `status_details` depend on the `status` of the batch job. When `status` is `ready_for_upload`, `status_details` contains the presigned upload URL and its expiration timestamp. A presigned URL includes its own authorization, so you can upload your file to it without your API key. The URL accepts only `PUT` requests and expires 5 minutes after you create the batch job.

### Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `endpoint.path` | Yes | The API endpoint to target (for example, `/v1/subscriptions/:id/migrate`). See [Supported endpoints](https://docs.stripe.com/batch-api/supported-endpoints.md). |
| `endpoint.http_method` | Yes | The HTTP method of the target endpoint, either `post` or `delete`. Batch jobs don’t support `get`. |
| `skip_validation` | Yes | Set to `true` to skip input file validation and start processing immediately, or `false` to validate the input file before processing. |
| `notification_suppression` | No | Controls whether webhooks from the underlying API operations are delivered. Set `{"scope": "all"}` to suppress operation-level webhooks. Batch-level events are always delivered regardless of this setting. Defaults to `{"scope": "none"}`. |
| `metadata` | No | Key-value pairs for your internal tracking. Metadata is returned on the batch job object. |

## Upload the input file

After creating the batch job, upload your input file to the URL in `status_details.ready_for_upload.upload_url.url`. Use a `PUT` request with the file contents:

```bash
curl {UPLOAD_URL} \
  -X PUT \
  -T input.jsonl \
  -H "Content-Type: application/jsonlines"
```

The input file for this request must be a JSONL file, and the content type must be `application/jsonlines`. After the upload completes, Stripe automatically starts processing. There’s no separate `start` step.

> A `200` response to the `PUT` comes from storage (Amazon S3), which accepts the raw bytes directly through the presigned URL. It confirms only that the upload succeeded and that the `Content-Type` header was correct. It doesn’t mean Stripe has inspected the file or that the contents passed validation.
> 
> File-body validation (valid JSONL, required fields, and so on) runs asynchronously after the upload. When `skip_validation` is `false`, the job moves to `validating` and then to `validation_failed` if the contents are invalid.
> 
> To learn the outcome, [poll the batch job](https://docs.stripe.com/batch-api/create.md#monitor-job-status) (`GET /v2/core/batch_jobs/{BATCH_JOB_ID}`) and inspect its `status` and `status_details`.

The upload URL expires 5 minutes after batch job creation. Check the `expires_at` field for the exact deadline. If the URL expires before you upload the file, the job status changes to `upload_timeout`, and you must create a new batch job. Generate the input file before you create the batch job so you can upload it promptly.

### Input file format

The file must be UTF-8 encoded and use JSONL format (newline-delimited JSON, one object per line). Each line represents a single API request to the target endpoint. CSV and other formats aren’t supported.

The default limit is 2 million lines per file, but some endpoints have lower limits. Check your target endpoint’s limit in [Supported endpoints](https://docs.stripe.com/batch-api/supported-endpoints.md). Stripe counts the lines after the upload completes, and jobs that exceed the endpoint’s limit transition to `validation_failed` status without processing any requests, even when `skip_validation` is `true`.

To process more lines, split the workload into multiple batch jobs that each stay at or below the endpoint’s limit. Submit them sequentially and wait for one job to finish before you create the next. Running several large batch jobs concurrently can be slower and less reliable than running the same work as sequential jobs. If you need more capacity than this, contact [Stripe support](https://support.stripe.com/contact).

Each JSON object supports these fields:

| Field | Required | Description |
| --- | --- | --- |
| `id` | Yes | An arbitrary unique key for this input line. Use it to correlate the request with its result. It must match `/^[A-Za-z0-9_-]+$/` and doesn’t need to match an object ID or a path parameter. |
| `path_params` | Conditional | Path parameters for the endpoint. Required when the endpoint path includes placeholders (for example, `:id`). The keys in `path_params` must match the placeholders in the endpoint path exactly. |
| `params` | No | Request body parameters for the API call. Variations can occur based on the API method. |
| `context` | No | A Stripe account ID. Use this to execute the request against a specific account, such as a connected account. |
| `api_version` | No | The API version to use for this request. Defaults to the version specified when creating the batch job. See [API versions](https://docs.stripe.com/batch-api/create.md#api-versions). |

### API versions

By default, Stripe uses the API version you specify when creating the batch job to execute all input requests. To use a different version for an individual request, set the `api_version` property on that input line.

Set `api_version` as a top-level property alongside `id` and `params`, not inside `params` or as a parameter on the create-job request. Requests in the same batch can use different versions, but must still target the same endpoint.

Use a valid named API version from the [API changelog](https://docs.stripe.com/changelog.md), including a preview version where applicable. Aliases such as `latest`, `development`, and `unsafe-development` aren’t accepted as line overrides.

A per-line version replaces the complete job-level version string. If a request needs beta flags, include them in that line’s version string. They aren’t inherited from the job, and normal access requirements still apply.

For a batch targeting `POST /v1/customers`, the first request uses the job’s version and the second uses `2026-07-29.dahlia`:

```json
{"id":"req_001","params":{"description":"Uses the job's API version"}}
{"id":"req_002","api_version":"2026-07-29.dahlia","params":{"description":"Uses the per-line API version"}}
```

### Example input file

Each example uses JSONL format, with one complete JSON object per line, so you can copy it directly into an input file. To see the example for an endpoint, select its path from the **Endpoint** list.

#### Endpoint - /v1/accounts (POST)

For the `POST /v1/accounts` endpoint:

```json
{"id": "req_001", "params": {"type": "custom", "country": "US", "capabilities": {"card_payments": {"requested": true}}}}
{"id": "req_002", "params": {"type": "custom", "country": "GB", "capabilities": {"card_payments": {"requested": true}}}}
```

#### Endpoint - /v1/accounts/:id (POST)

For the `POST /v1/accounts/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "acct_1AbCdEfGhIjKlMn"}, "params": {"business_type": "company", "company": {"name": "Updated Company Name"}}}
{"id": "req_002", "path_params": {"id": "acct_2BcDeFgHiJkLmNo"}, "params": {"business_type": "individual"}}
```

#### Endpoint - /v1/coupons (POST)

For the `POST /v1/coupons` endpoint:

```json
{"id": "req_001", "params": {"percent_off": 25, "duration": "repeating", "duration_in_months": 3}}
{"id": "req_002", "context": "{{CONNECTED_ACCOUNT_ID}}", "params": {"amount_off": 500, "currency": "usd", "duration": "once", "name": "Summer Sale"}}
```

#### Endpoint - /v1/coupons/:coupon (POST)

For the `POST /v1/coupons/:coupon` endpoint:

```json
{"id": "req_001", "path_params": {"coupon": "nVJYDOag"}, "params": {"name": "Summer Sale"}}
{"id": "req_002", "path_params": {"coupon": "Z4OV52SU"}, "params": {"metadata": {"campaign": "winter_2025"}}}
```

#### Endpoint - /v1/coupons/:coupon (DELETE)

For the `DELETE /v1/coupons/:coupon` endpoint:

```json
{"id": "req_001", "path_params": {"coupon": "nVJYDOag"}}
{"id": "req_002", "path_params": {"coupon": "Z4OV52SU"}}
```

#### Endpoint - /v1/credit_notes (POST)

For the `POST /v1/credit_notes` endpoint:

```json
{"id": "req_001", "params": {"invoice": "in_1AbCdEfGhIjKlMn", "amount": 1000}}
{"id": "req_002", "params": {"invoice": "in_2BcDeFgHiJkLmNo", "amount": 500, "memo": "Service credit"}}
```

#### Endpoint - /v1/credit_notes/:id (POST)

For the `POST /v1/credit_notes/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "cn_1AbCdEfGhIjKlMn"}, "params": {"memo": "Updated via batch"}}
{"id": "req_002", "path_params": {"id": "cn_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"order_id": "order_001"}}}
```

#### Endpoint - /v1/credit_notes/:id/void (POST)

For the `POST /v1/credit_notes/:id/void` endpoint:

```json
{"id": "req_001", "path_params": {"id": "cn_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "cn_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/customers (POST)

For the `POST /v1/customers` endpoint:

```json
{"id": "req_001", "params": {"email": "alice@example.com", "name": "Alice Smith"}}
{"id": "req_002", "params": {"email": "bob@example.com", "name": "Bob Jones", "phone": "+18005550123"}}
{"id": "req_003", "context": "{{CONNECTED_ACCOUNT_ID}}", "params": {"email": "carol@example.com", "name": "Carol White", "metadata": {"import_id": "legacy_001"}}}
```

#### Endpoint - /v1/customers/:customer/bank_accounts/:id (POST)

For the `POST /v1/customers/:customer/bank_accounts/:id` endpoint:

```json
{"id": "req_001", "path_params": {"customer": "cus_1AbCdEfGhIjKlMn", "id": "ba_1AbCdEfGhIjKlMn"}, "params": {"account_holder_name": "Jane Doe"}}
{"id": "req_002", "path_params": {"customer": "cus_2BcDeFgHiJkLmNo", "id": "ba_2BcDeFgHiJkLmNo"}, "params": {"account_holder_name": "John Smith"}}
```

#### Endpoint - /v1/customers/:customer/tax_ids (POST)

For the `POST /v1/customers/:customer/tax_ids` endpoint:

```json
{"id": "req_001", "path_params": {"customer": "cus_1AbCdEfGhIjKlMn"}, "params": {"type": "eu_vat", "value": "DE123456789"}}
{"id": "req_002", "path_params": {"customer": "cus_2BcDeFgHiJkLmNo"}, "params": {"type": "us_ein", "value": "12-3456789"}}
```

#### Endpoint - /v1/customers/:customer/tax_ids/:id (DELETE)

For the `DELETE /v1/customers/:customer/tax_ids/:id` endpoint:

```json
{"id": "req_001", "path_params": {"customer": "cus_1AbCdEfGhIjKlMn", "id": "txi_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"customer": "cus_2BcDeFgHiJkLmNo", "id": "txi_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/customers/:id (POST)

For the `POST /v1/customers/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "cus_1AbCdEfGhIjKlMn"}, "params": {"name": "Jenny Rosen", "email": "jenny@example.com"}}
{"id": "req_002", "path_params": {"id": "cus_2BcDeFgHiJkLmNo"}, "params": {"name": "John Smith", "metadata": {"tier": "premium"}}}
{"id": "req_003", "context": "{{CONNECTED_ACCOUNT_ID}}", "path_params": {"id": "cus_3CdEfGhIjKlMnOp"}, "params": {"description": "Updated by batch"}}
```

#### Endpoint - /v1/customers/:id (DELETE)

For the `DELETE /v1/customers/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "cus_1AbCdEfGhIjKlMn"}, "params": {}}
{"id": "req_002", "path_params": {"id": "cus_2BcDeFgHiJkLmNo"}, "params": {}}
```

#### Endpoint - /v1/disputes/:dispute/close (POST)

For the `POST /v1/disputes/:dispute/close` endpoint:

```json
{"id": "req_001", "path_params": {"dispute": "dp_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"dispute": "dp_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/entitlements/features (POST)

For the `POST /v1/entitlements/features` endpoint:

```json
{"id": "req_001", "params": {"name": "Premium Access", "lookup_key": "premium_access"}}
{"id": "req_002", "params": {"name": "Advanced Analytics", "lookup_key": "advanced_analytics"}}
```

#### Endpoint - /v1/entitlements/features/:id (POST)

For the `POST /v1/entitlements/features/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "feat_1AbCdEfGhIjKlMn"}, "params": {"name": "Updated Feature Name"}}
{"id": "req_002", "path_params": {"id": "feat_2BcDeFgHiJkLmNo"}, "params": {"active": false}}
```

#### Endpoint - /v1/invoiceitems (POST)

For the `POST /v1/invoiceitems` endpoint:

```json
{"id": "req_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "amount": 1000, "currency": "usd", "description": "Consulting fee"}}
{"id": "req_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "amount": 2500, "currency": "usd", "description": "Platform fee"}}
```

#### Endpoint - /v1/invoiceitems/:id (POST)

For the `POST /v1/invoiceitems/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "ii_1AbCdEfGhIjKlMn"}, "params": {"description": "Updated consulting fee"}}
{"id": "req_002", "path_params": {"id": "ii_2BcDeFgHiJkLmNo"}, "params": {"amount": 3000}}
```

#### Endpoint - /v1/invoiceitems/:id (DELETE)

For the `DELETE /v1/invoiceitems/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "ii_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "ii_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/invoices (POST)

For the `POST /v1/invoices` endpoint:

```json
{"id": "req_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "collection_method": "send_invoice", "days_until_due": 30}}
{"id": "req_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "collection_method": "charge_automatically", "metadata": {"order_id": "order_001"}}}
```

#### Endpoint - /v1/invoices/:id (POST)

For the `POST /v1/invoices/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "in_1AbCdEfGhIjKlMn"}, "params": {"collection_method": "send_invoice", "days_until_due": 30}}
{"id": "req_002", "path_params": {"id": "in_2BcDeFgHiJkLmNo"}, "params": {"description": "Updated invoice description"}}
```

#### Endpoint - /v1/invoices/:id/pay (POST)

For the `POST /v1/invoices/:id/pay` endpoint:

```json
{"id": "req_001", "path_params": {"id": "in_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "in_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/invoices/:invoice/add_lines (POST)

For the `POST /v1/invoices/:invoice/add_lines` endpoint:

```json
{"id": "req_001", "path_params": {"invoice": "in_1AbCdEfGhIjKlMn"}, "params": {"lines": [{"amount": 1000, "description": "Consulting services"}]}}
{"id": "req_002", "path_params": {"invoice": "in_2BcDeFgHiJkLmNo"}, "params": {"lines": [{"amount": 2500, "description": "Platform fee"}]}}
```

#### Endpoint - /v1/invoices/:invoice/mark_uncollectible (POST)

For the `POST /v1/invoices/:invoice/mark_uncollectible` endpoint:

```json
{"id": "req_001", "path_params": {"invoice": "in_1AbCdEfGhIjKlMn"}, "params": {}}
{"id": "req_002", "path_params": {"invoice": "in_2BcDeFgHiJkLmNo"}, "params": {}}
```

#### Endpoint - /v1/invoices/:invoice/void (POST)

For the `POST /v1/invoices/:invoice/void` endpoint:

```json
{"id": "req_001", "path_params": {"invoice": "in_1AbCdEfGhIjKlMn"}, "params": {}}
{"id": "req_002", "path_params": {"invoice": "in_2BcDeFgHiJkLmNo"}, "params": {}}
```

#### Endpoint - /v1/issuing/cards/:card (POST)

For the `POST /v1/issuing/cards/:card` endpoint:

```json
{"id": "req_001", "path_params": {"card": "ic_1AbCdEfGhIjKlMn"}, "params": {"metadata": {"order_id": "order_001"}}}
{"id": "req_002", "path_params": {"card": "ic_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"order_id": "order_002"}}}
```

#### Endpoint - /v1/issuing/disputes (POST)

For the `POST /v1/issuing/disputes` endpoint:

```json
{"id": "req_001", "params": {"transaction": "ipi_1AbCdEfGhIjKlMn", "evidence": {"reason": "fraudulent", "fraudulent": {"explanation": "I did not authorize this transaction"}}}}
{"id": "req_002", "params": {"transaction": "ipi_2BcDeFgHiJkLmNo", "evidence": {"reason": "fraudulent", "fraudulent": {"explanation": "I did not authorize this transaction"}}}}
```

#### Endpoint - /v1/issuing/disputes/:dispute (POST)

For the `POST /v1/issuing/disputes/:dispute` endpoint:

```json
{"id": "req_001", "path_params": {"dispute": "idp_1AbCdEfGhIjKlMn"}, "params": {"metadata": {"case_id": "case_001"}}}
{"id": "req_002", "path_params": {"dispute": "idp_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"case_id": "case_002"}}}
```

#### Endpoint - /v1/issuing/disputes/:dispute/submit (POST)

For the `POST /v1/issuing/disputes/:dispute/submit` endpoint:

```json
{"id": "req_001", "path_params": {"dispute": "idp_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"dispute": "idp_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/payment_methods (POST)

For the `POST /v1/payment_methods` endpoint:

```json
{"id": "req_001", "params": {"type": "card", "card": {"token": "tok_visa"}}}
{"id": "req_002", "params": {"type": "card", "card": {"token": "tok_mastercard"}}}
```

#### Endpoint - /v1/payment_methods/:payment_method (POST)

For the `POST /v1/payment_methods/:payment_method` endpoint:

```json
{"id": "req_001", "path_params": {"payment_method": "pm_1AbCdEfGhIjKlMn"}, "params": {"billing_details": {"name": "Jane Doe"}}}
{"id": "req_002", "path_params": {"payment_method": "pm_2BcDeFgHiJkLmNo"}, "params": {"billing_details": {"name": "John Smith"}}}
```

#### Endpoint - /v1/plans (POST)

For the `POST /v1/plans` endpoint:

```json
{"id": "req_001", "params": {"amount": 1000, "currency": "usd", "interval": "month", "product": "prod_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "params": {"amount": 2500, "currency": "usd", "interval": "year", "product": "prod_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/plans/:id (POST)

For the `POST /v1/plans/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "plan_1AbCdEfGhIjKlMn"}, "params": {"nickname": "Monthly standard"}}
{"id": "req_002", "path_params": {"id": "plan_2BcDeFgHiJkLmNo"}, "params": {"active": "false"}}
```

#### Endpoint - /v1/plans/:id (DELETE)

For the `DELETE /v1/plans/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "plan_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "plan_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/prices/:id (POST)

For the `POST /v1/prices/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "price_1AbCdEfGhIjKlMn"}, "params": {"active": false}}
{"id": "req_002", "path_params": {"id": "price_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"tier": "premium"}}}
```

#### Endpoint - /v1/products (POST)

For the `POST /v1/products` endpoint:

```json
{"id": "req_001", "params": {"name": "Premium Widget"}}
{"id": "req_002", "context": "{{CONNECTED_ACCOUNT_ID}}", "params": {"name": "Basic Widget", "description": "An affordable widget", "metadata": {"category": "widgets"}}}
```

#### Endpoint - /v1/products/:id (POST)

For the `POST /v1/products/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "prod_1AbCdEfGhIjKlMn"}, "params": {"name": "Updated Product Name", "description": "New description"}}
{"id": "req_002", "path_params": {"id": "prod_2BcDeFgHiJkLmNo"}, "params": {"active": false}}
```

#### Endpoint - /v1/products/:id (DELETE)

For the `DELETE /v1/products/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "prod_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "prod_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/products/:product/features (POST)

For the `POST /v1/products/:product/features` endpoint:

```json
{"id": "req_001", "path_params": {"product": "prod_1AbCdEfGhIjKlMn"}, "params": {"entitlement_feature": "feat_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"product": "prod_2BcDeFgHiJkLmNo"}, "params": {"entitlement_feature": "feat_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/products/:product/features/:id (DELETE)

For the `DELETE /v1/products/:product/features/:id` endpoint:

```json
{"id": "req_001", "path_params": {"product": "prod_1AbCdEfGhIjKlMn", "id": "prodft_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"product": "prod_2BcDeFgHiJkLmNo", "id": "prodft_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/promotion_codes (POST)

For the `POST /v1/promotion_codes` endpoint:

```json
{"id": "req_001", "params": {"promotion": {"type": "coupon", "coupon": "nVJYDOag"}, "code": "SUMMER25"}}
{"id": "req_002", "params": {"promotion": {"type": "coupon", "coupon": "Z4OV52SU"}, "code": "WINTER50", "max_redemptions": 100}}
```

#### Endpoint - /v1/promotion_codes/:id (POST)

For the `POST /v1/promotion_codes/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "promo_1AbCdEfGhIjKlMn"}, "params": {"active": false}}
{"id": "req_002", "path_params": {"id": "promo_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"tier": "premium"}}}
```

#### Endpoint - /v1/quotes (POST)

For the `POST /v1/quotes` endpoint:

```json
{"id": "req_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "line_items": [{"price": "price_1AbCdEfGhIjKlMn", "quantity": 1}]}}
{"id": "req_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "line_items": [{"price": "price_2BcDeFgHiJkLmNo", "quantity": 5}], "description": "Annual renewal"}}
```

#### Endpoint - /v1/quotes/:quote (POST)

For the `POST /v1/quotes/:quote` endpoint:

```json
{"id": "req_001", "path_params": {"quote": "qt_1AbCdEfGhIjKlMn"}, "params": {"description": "Updated by batch"}}
{"id": "req_002", "path_params": {"quote": "qt_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"campaign": "q3_renewals"}}}
```

#### Endpoint - /v1/quotes/:quote/accept (POST)

For the `POST /v1/quotes/:quote/accept` endpoint:

```json
{"id": "req_001", "path_params": {"quote": "qt_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"quote": "qt_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/quotes/:quote/cancel (POST)

For the `POST /v1/quotes/:quote/cancel` endpoint:

```json
{"id": "req_001", "path_params": {"quote": "qt_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"quote": "qt_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/quotes/:quote/finalize (POST)

For the `POST /v1/quotes/:quote/finalize` endpoint:

```json
{"id": "req_001", "path_params": {"quote": "qt_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"quote": "qt_2BcDeFgHiJkLmNo"}, "params": {"expires_at": 1798761600}}
```

#### Endpoint - /v1/radar/value_list_items (POST)

For the `POST /v1/radar/value_list_items` endpoint:

```json
{"id": "req_001", "params": {"value_list": "rsl_1AbCdEfGhIjKlMn", "value": "1.2.3.4"}}
{"id": "req_002", "params": {"value_list": "rsl_1AbCdEfGhIjKlMn", "value": "5.6.7.8"}}
```

#### Endpoint - /v1/radar/value_lists/:value_list (POST)

For the `POST /v1/radar/value_lists/:value_list` endpoint:

```json
{"id": "req_001", "path_params": {"value_list": "rsl_1AbCdEfGhIjKlMn"}, "params": {"name": "Emails for manual review"}}
{"id": "req_002", "path_params": {"value_list": "rsl_2BcDeFgHiJkLmNo"}, "params": {"name": "IP addresses for manual review"}}
```

#### Endpoint - /v1/subscription_items (POST)

For the `POST /v1/subscription_items` endpoint:

```json
{"id": "req_001", "params": {"subscription": "sub_1AbCdEfGhIjKlMn", "price": "price_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "params": {"subscription": "sub_2BcDeFgHiJkLmNo", "price": "price_2BcDeFgHiJkLmNo", "quantity": 2}}
```

#### Endpoint - /v1/subscription_items/:item (POST)

For the `POST /v1/subscription_items/:item` endpoint:

```json
{"id": "req_001", "path_params": {"item": "si_1AbCdEfGhIjKlMn"}, "params": {"price": "price_1AbCdEfGhIjKlMn", "quantity": 5}}
{"id": "req_002", "path_params": {"item": "si_2BcDeFgHiJkLmNo"}, "params": {"price": "price_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/subscription_items/:item (DELETE)

For the `DELETE /v1/subscription_items/:item` endpoint:

```json
{"id": "req_001", "path_params": {"item": "si_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"item": "si_2BcDeFgHiJkLmNo"}, "params": {"clear_usage": true}}
```

#### Endpoint - /v1/subscription_schedules (POST)

For the `POST /v1/subscription_schedules` endpoint:

```json
{"id": "req_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "start_date": 1640995200, "phases": [{"items": [{"price": "price_1AbCdEfGhIjKlMn", "quantity": 1}], "duration": {"interval": "month", "interval_count": 12}}]}}
{"id": "req_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "start_date": 1640995200, "phases": [{"items": [{"price": "price_2BcDeFgHiJkLmNo", "quantity": 2}], "duration": {"interval": "month", "interval_count": 6}}]}}
```

#### Endpoint - /v1/subscription_schedules/:id (POST)

For the `POST /v1/subscription_schedules/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "sub_sched_1AbCdEfGhIjKlMn"}, "params": {"end_behavior": "cancel"}}
{"id": "req_002", "path_params": {"id": "sub_sched_2BcDeFgHiJkLmNo"}, "params": {"end_behavior": "release"}}
```

#### Endpoint - /v1/subscription_schedules/:id/cancel (POST)

For the `POST /v1/subscription_schedules/:id/cancel` endpoint:

```json
{"id": "req_001", "path_params": {"id": "sub_sched_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "sub_sched_2BcDeFgHiJkLmNo"}}
```

#### Endpoint - /v1/subscription_schedules/:schedule/release (POST)

For the `POST /v1/subscription_schedules/:schedule/release` endpoint:

```json
{"id": "req_001", "path_params": {"schedule": "sub_sched_1AbCdEfGhIjKlMn"}, "params": {}}
{"id": "req_002", "path_params": {"schedule": "sub_sched_2BcDeFgHiJkLmNo"}, "params": {"preserve_cancel_date": true}}
```

#### Endpoint - /v1/subscriptions (POST)

For the `POST /v1/subscriptions` endpoint:

```json
{"id": "req_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "items": [{"price": "price_1AbCdEfGhIjKlMn"}]}}
{"id": "req_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "items": [{"price": "price_2BcDeFgHiJkLmNo", "quantity": 3}]}}
```

#### Endpoint - /v1/subscriptions/:id (POST)

For the `POST /v1/subscriptions/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "sub_1AbCdEfGhIjKlMn"}, "params": {"description": "Updated subscription description"}}
{"id": "req_002", "path_params": {"id": "sub_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"migration_batch": "v2"}}}
{"id": "req_003", "context": "{{CONNECTED_ACCOUNT_ID}}", "path_params": {"id": "sub_3CdEfGhIjKlMnOp"}, "params": {"cancel_at_period_end": true}}
```

#### Endpoint - /v1/subscriptions/:id (DELETE)

For the `DELETE /v1/subscriptions/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "sub_1AbCdEfGhIjKlMn"}}
{"id": "req_002", "path_params": {"id": "sub_2BcDeFgHiJkLmNo"}, "params": {"cancellation_details": {"comment": "Customer requested cancellation"}}}
```

#### Endpoint - /v1/subscriptions/:id/migrate (POST)

For the `POST /v1/subscriptions/:id/migrate` endpoint:

```json
{"id": "req_001", "path_params": {"id": "sub_1AbCdEfGhIjKlMn"}, "params": {"billing_mode": {"type": "flexible"}}}
{"id": "req_002", "context": "{{CONNECTED_ACCOUNT_ID}}", "path_params": {"id": "sub_2BcDeFgHiJkLmNo"}, "params": {"billing_mode": {"type": "flexible", "flexible": {"proration_discounts": "included"}}}}
```

#### Endpoint - /v1/subscriptions/:subscription/pause (POST)

For the `POST /v1/subscriptions/:subscription/pause` endpoint:

```json
{"id": "req_001", "path_params": {"subscription": "sub_1AbCdEfGhIjKlMn"}, "params": {}}
{"id": "req_002", "path_params": {"subscription": "sub_2BcDeFgHiJkLmNo"}, "params": {}}
```

#### Endpoint - /v1/subscriptions/:subscription/resume (POST)

For the `POST /v1/subscriptions/:subscription/resume` endpoint:

```json
{"id": "req_001", "path_params": {"subscription": "sub_1AbCdEfGhIjKlMn"}, "params": {"billing_cycle_anchor": "now"}}
{"id": "req_002", "path_params": {"subscription": "sub_2BcDeFgHiJkLmNo"}, "params": {"billing_cycle_anchor": "unchanged"}}
```

#### Endpoint - /v1/tax/registrations (POST)

For the `POST /v1/tax/registrations` endpoint:

```json
{"id": "req_001", "params": {"country": "IE", "country_options": {"ie": {"type": "standard"}}, "active_from": "now"}}
{"id": "req_002", "params": {"country": "DE", "country_options": {"de": {"type": "standard"}}, "active_from": "now"}}
```

#### Endpoint - /v1/tax/registrations/:id (POST)

For the `POST /v1/tax/registrations/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "taxreg_1abc"}, "params": {"expires_at": 1735689600}}
{"id": "req_002", "path_params": {"id": "taxreg_2def"}, "params": {"expires_at": 1735689600}}
```

#### Endpoint - /v1/tax/settings (POST)

For the `POST /v1/tax/settings` endpoint:

```json
{"id": "req_001", "params": {"defaults": {"tax_code": "txcd_10000000"}}}
```

#### Endpoint - /v1/tax/transactions/create_reversal (POST)

For the `POST /v1/tax/transactions/create_reversal` endpoint:

```json
{"id": "req_001", "params": {"original_transaction": "tax_txn_1abc", "reference": "refund_001", "mode": "full"}}
{"id": "req_002", "params": {"original_transaction": "tax_txn_2def", "reference": "refund_002", "mode": "full"}}
```

#### Endpoint - /v1/tax_rates/:id (POST)

For the `POST /v1/tax_rates/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "txr_1abc"}, "params": {"active": false}}
{"id": "req_002", "path_params": {"id": "txr_2def"}, "params": {"display_name": "Updated Tax"}}
```

#### Endpoint - /v1/transfers (POST)

For the `POST /v1/transfers` endpoint:

```json
{"id": "req_001", "params": {"destination": "acct_1AbCdEfGhIjKlMn", "currency": "usd", "amount": 1000}}
{"id": "req_002", "params": {"destination": "acct_2BcDeFgHiJkLmNo", "currency": "usd", "amount": 2500}}
```

#### Endpoint - /v1/transfers/:id (POST)

For the `POST /v1/transfers/:id` endpoint:

```json
{"id": "req_001", "path_params": {"id": "tr_1AbCdEfGhIjKlMn"}, "params": {"description": "Updated transfer description"}}
{"id": "req_002", "path_params": {"id": "tr_2BcDeFgHiJkLmNo"}, "params": {"metadata": {"order_id": "6735"}}}
```

Each `id` must be unique within the file. Stripe uses it to correlate requests with results, because the results file isn’t ordered the same way as the input file.

## Monitor job status

You can track your batch job by polling the retrieve endpoint or by listening for [webhook events](https://docs.stripe.com/batch-api/create.md#webhook-events). We recommend using webhook events for production integrations.

### Poll for status

```curl
curl https://api.stripe.com/v2/core/batch_jobs/batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

While the job is running, `status_details` includes real-time progress counts:

```json
{
  "status": "in_progress",
  "status_details": {
    "in_progress": {
      "success_count": "1",
      "failure_count": "0"
    }
  }
}
```

During the `validating` phase, `status_details` includes a `validated_count` field that shows how many rows Stripe has validated so far.

Batch job API calls appear in the Stripe Dashboard or Workbench request logs. The underlying API calls don’t appear in the request logs. Use the retrieve endpoint or webhook events to monitor progress. To debug individual request failures, check the results file.

### Job lifecycle

After you upload the input file, the batch job progresses through these statuses:

| Status | Description |
| --- | --- |
| `ready_for_upload` | The batch job was created and is waiting for the input file. |
| `validating` | Stripe accepted the uploaded file and is validating it. Skipped when `skip_validation` is `true`. |
| `in_progress` | Validation passed (or was skipped) and Stripe is processing requests. |
| `complete` | All requests have been processed. Results are available for download. |
| `cancelling` | A cancellation was requested. Stripe is finishing in-flight requests. |

### Terminal statuses

| Status | Description |
| --- | --- |
| `validation_failed` | The input file contains errors or exceeds the endpoint’s line limit. Stripe processed no requests. Check the batch job object for error details. Line-limit failures can occur even when `skip_validation` is `true`. |
| `batch_failed` | An unexpected error occurred during processing. |
| `canceled` | The batch job was canceled. Partial results might be available. |
| `upload_timeout` | The upload URL expired before the file was uploaded. Create a new batch job. |
| `timeout` | The batch job exceeded the maximum processing duration of 7 days. Partial results might be available. |

### Validation

When `skip_validation` is `false`, Stripe validates the entire input file before processing any requests. This validation catches errors such as:

- Invalid JSON on any line
- Missing or invalid `id` fields
- Duplicate IDs
- Missing required `path_params` for the target endpoint
- Invalid `api_version` values

For `/v1` endpoints, validation also checks the parameters in each request, so unknown parameters and invalid parameter values fail validation. Errors that depend on the state of the objects you reference, such as migrating a subscription that uses an unsupported feature, only appear when Stripe executes the request. These failures appear in the results file with a non-`200` status. To catch them before you run a large batch, [test your input with a small batch](https://docs.stripe.com/batch-api/best-practices.md#test-with-a-small-batch-first) first.

For `/v2` endpoints, pre-validation checks the request envelope, not the body parameters. Body parameter errors appear during execution as per-line errors in the results file, while other requests can succeed.

If validation fails, the status changes to `validation_failed`, and Stripe doesn’t attempt any requests. The batch job object includes details about the first error it encounters.

When `skip_validation` is `true`, the job transitions directly from `ready_for_upload` to `in_progress` after upload, unless the file exceeds the endpoint’s line limit. Files that exceed this limit transition to `validation_failed` without processing any requests. Errors in individual requests appear in the results file instead of blocking the entire batch. A line with an invalid `api_version` returns a `400` status with `Invalid API version.` without executing its API request. Other valid lines can still run.

### Webhook events

Batch jobs emit v2 thin events for every lifecycle transition. To receive these events, you must configure a [v2 event destination](https://docs.stripe.com/events/set-up-events.md).

Before processing events, [verify webhook signatures](https://docs.stripe.com/events/set-up-events.md#signature-checking) using the signing secret for your v2 event destination.

Batch job events require v2 event destinations. They aren’t delivered to v1 webhook endpoints.

The following events are available:

| Event type | Description |
| --- | --- |
| `v2.core.batch_job.created` | A batch job was created. |
| `v2.core.batch_job.ready_for_upload` | The batch job is ready for file upload. |
| `v2.core.batch_job.validating` | File upload complete, validation in progress. |
| `v2.core.batch_job.validation_failed` | Input file validation failed. |
| `v2.core.batch_job.completed` | All requests have been processed. |
| `v2.core.batch_job.batch_failed` | The batch job failed unexpectedly. |
| `v2.core.batch_job.canceled` | The batch job was canceled. |
| `v2.core.batch_job.timeout` | The batch job exceeded maximum processing duration. |
| `v2.core.batch_job.upload_timeout` | The upload URL expired before the file was uploaded. |
| `v2.core.batch_job.updated` | The batch job status or progress changed. |

Batch job events are thin events that reference the batch job through `related_object`. To correlate an event with your internal systems, retrieve the batch job and read its `metadata` field.

When `notification_suppression` is set to `{"scope": "all"}`, webhooks from the underlying API operations (for example, subscription update events) are suppressed. Batch-level events listed above are always delivered regardless of this setting.

## Download the results

When the batch job reaches `complete` status, the `status_details` field includes a summary of successes and failures, along with a presigned download URL for the output file:

```json
{
  "id": "batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz",
  "object": "v2.core.batch_job",
  "created": "2026-03-09T20:55:31.000Z",
  "skip_validation": true,
  "status": "complete",
  "status_details": {
    "complete": {
      "success_count": "2",
      "failure_count": "0",
      "output_file": {
        "content_type": "application/jsonlines",
        "size": "8514",
        "download_url": {
          "expires_at": "2026-03-09T22:05:31.000Z",
          "url": "https://stripeusercontent.com/files/download/..."
        }
      }
    }
  }
}
```

Download the file using the URL in `status_details.complete.output_file.download_url.url`. Stripe provides an output file when the batch job reaches any of these states:

- `complete`
- `canceled`
- `timeout`
- `validation_failed`

If the job reaches `batch_failed` after processing some requests, `status_details.batch_failed.partial_output_file` contains the results processed before the failure. This field is absent if the job failed before producing any output.

To see when the download URL expires, check the `expires_at` field for the deadline.

The results file contains both successful and failed requests in a single file. To find failures, filter for rows where `status` isn’t `200`.

### Results file format

The output file uses JSONL format (one JSON object per line). Each line contains these fields:

| Field | Description |
| --- | --- |
| `id` | The request ID from the input file. Use this to correlate results with requests. |
| `response` | The full API response object. Contains the resource on success, or an error object on failure. |
| `status` | The HTTP status code as an integer (for example, `200`, `402`). |
| `context` | The connected account the request ran against. |

### Example results file

Successful requests return the full API resource in the `response` field:

```json
{
  "id": "req_001",
  "response": {
    "id": "sub_1AbCdEfGhIjKlMn",
    "object": "subscription",
    "status": "active",
    "billing_cycle_anchor": 1710021331,
    "current_period_end": 1712613331,
    "current_period_start": 1710021331
  },
  "status": 200
}
{
  "id": "req_002",
  "response": {
    "id": "sub_2BcDeFgHiJkLmNo",
    "object": "subscription",
    "status": "active",
    "billing_cycle_anchor": 1710021331,
    "current_period_end": 1712613331,
    "current_period_start": 1710021331
  },
  "status": 200
}
```

Failed requests return an error object:

```json
{
  "id": "req_003",
  "response": {
    "error": {
      "message": "No such subscription: 'sub_3CdEfGhIjKlMnOp'",
      "param": "subscription",
      "type": "invalid_request_error"
    }
  },
  "status": 404
}
```

When an input line includes a `context`, the corresponding output includes it:

```json
{
  "id": "req_001",
  "context": "{{CONNECTED_ACCOUNT_ID}}",
  "response": {
    "id": "sub_1AbCdEfGhIjKlMn",
    "object": "subscription",
    "status": "active"
  },
  "status": 200
}
```

> Stripe doesn’t process requests in input order, and the results file doesn’t follow the order of the input file. Results from a small test file might appear in order, but don’t rely on that for any file size. Always use the `id` field to match each result to its request.

## Create related objects across batches

Each request in a batch runs independently, so a request can’t reference an object that another request in the same batch creates. To create related objects, such as customers and their subscriptions, run a separate batch job for each step:

1. Create a batch job for the first endpoint (for example, `POST /v1/customers`). Give each line an `id` that identifies the record in your system.

   ```json
   {"id": "user_001", "params": {"email": "alice@example.com"}}
   {"id": "user_002", "params": {"email": "bob@example.com"}}
   ```

2. When the first job finishes, download the results file and map each `id` to the Stripe object ID in `response.id`. Leave lines where the `status` field isn’t `200` out of the next batch, and handle those failures separately.

3. Create a second batch job for the next endpoint (for example, `POST /v1/subscriptions`) and use the customer IDs from the first results file in each line.

   ```json
   {"id": "user_001", "params": {"customer": "cus_1AbCdEfGhIjKlMn", "items": [{"price": "price_1AbCdEfGhIjKlMn"}]}}
   {"id": "user_002", "params": {"customer": "cus_2BcDeFgHiJkLmNo", "items": [{"price": "price_1AbCdEfGhIjKlMn"}]}}
   ```

Wait for each job to finish before you create the next one. Because results aren’t ordered, always build the mapping from the `id` field, not from the line position.

## Cancel a batch job

You can cancel a batch job that hasn’t completed yet by sending a `POST` request:

```curl
curl -X POST https://api.stripe.com/v2/core/batch_jobs/batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Cancellation is asynchronous. The job first transitions to `cancelling` while in-flight requests finish, then to `canceled`. Any partial results from requests processed before cancellation are available in the results file.

## Use with Connect

Platform accounts can run batch jobs on behalf of connected accounts. Create the batch job using your platform’s API key as normal. To target a connected account for individual requests in the input file, set the `context` field to the connected account ID. This is the per-request equivalent of the `Stripe-Account` header in direct API calls.

```curl
curl -X POST https://api.stripe.com/v2/core/batch_jobs \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "skip_validation": false,
    "endpoint": {
        "path": "/v1/subscriptions/:id/migrate",
        "http_method": "post"
    }
  }'
```

In the input file, add `context` to each line that should run as a connected account:

```json
{"id": "req_001", "context": "acct_1AbCdEfGhIjKlMn", "path_params": {"id": "sub_1AbCdEfGhIjKlMn"}, "params": {"billing_mode": {"type": "flexible"}}}
{"id": "req_002", "context": "acct_2BcDeFgHiJkLmNo", "path_params": {"id": "sub_2BcDeFgHiJkLmNo"}, "params": {"billing_mode": {"type": "flexible"}}}
{"id": "req_003", "path_params": {"id": "sub_3CdEfGhIjKlMnOp"}, "params": {"billing_mode": {"type": "flexible"}}}
```

Lines without `context` run as the platform account. Lines with `context` run as the specified connected account. You can mix both in the same batch file.

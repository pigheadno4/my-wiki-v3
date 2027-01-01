<!-- Source URL: https://docs.stripe.com/payments/off-session-payments/batch-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Process off-session payments in bulk

Use the Batch Jobs API to submit a batch of off-session payment requests and have Stripe process them asynchronously.

The Batch Jobs API lets you submit a file containing many off-session payment requests and have Stripe process them asynchronously. You can use it in scenarios such as end-of-month billing runs, large numbers of subscription renewals, or one-time bulk charges to a large customer base.

Each line in the input file creates a [v2.payments.off_session_payment](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=preview) object. For each off-session payment object, Stripe attempts authorization and delivers related events to your [event destination](https://docs.stripe.com/events/how-events-work.md#event-destinations).

## Request access 

### Request access to Batch Off-Session Payments

Enter your email address below, and our team will contact you soon.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/off-session-payments/batch-payments" \
  -d '{"email": "EMAIL", "preview": "off_session_payments_private_preview"}'
```

## Before you begin

- Creating off-session payments in batches requires access to the private preview. [Set the API version](https://docs.stripe.com/sdks/set-version.md#set-the-api-version) to `2026-12-16.preview` or later when you create the batch job. You don’t need a `Stripe-Version` header when you upload to the presigned URL.
- You need an [event destination](https://docs.stripe.com/events/set-up-events.md) to track retries and final payment outcomes.
- The `customer` and `payment_method` in each input line must already exist in Stripe and be set up for off-session use before you submit the batch. See [Save a payment method for off-session use](https://docs.stripe.com/payments/checkout/save-and-reuse.md) for setup instructions.

To process a batch of off-session payments:

1. [Create a batch job](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#create-a-batch-job) targeting the Off-Session Payments endpoint.
2. [Upload the input file](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#upload-the-input-file) with your payment requests.
3. [Monitor job status](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#monitor-job-status) through webhook events or polling.
4. [Download and reconcile results](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#download-the-results).

## Create a batch job

Send a `POST` request to `/v2/core/batch_jobs`, specifying the Off-Session Payments endpoint as the target:

```curl
curl -X POST https://api.stripe.com/v2/core/batch_jobs \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "endpoint": {
        "path": "/v2/payments/off_session_payments",
        "http_method": "post"
    },
    "skip_validation": false
  }'
```

This returns a batch job object with `status: "ready_for_upload"`. The presigned upload URL and its expiration time are in `status_details.ready_for_upload.upload_url`:

```json
{
  "id": "batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz",
  "object": "v2.core.batch_job",
  "created": "2026-04-22T20:55:31.000Z",
  "skip_validation": false,
  "status": "ready_for_upload",
  "status_details": {
    "ready_for_upload": {
      "upload_url": {
        "expires_at": "2026-04-22T21:00:31.000Z",
        "url": "https://stripeusercontent.com/files/upload/..."
      }
    }
  }
}
```

The upload URL expires 5 minutes after batch job creation. Prepare your input file before creating the batch job so you can upload it immediately.

### Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `endpoint.path` | Yes | Must be `/v2/payments/off_session_payments`. |
| `endpoint.http_method` | Yes | Must be `post`. |
| `skip_validation` | Yes | Set to `true` to skip pre-validation and begin processing immediately, or `false` to validate the file before processing. When enabled, invalid lines fail during processing and appear as per-line errors in the results file instead of causing the entire batch job to fail up front. |
| `notification_suppression` | No | Controls whether Stripe delivers individual payment webhooks. Defaults to `{"scope": "none"}`. The results file can show the initial authorization outcome. Keep notifications enabled and listen for `v2.payments.off_session_payment.*` events to track retries and final outcomes. |
| `metadata` | No | Key-value pairs for your internal tracking. Retrieve the batch job referenced by an event to read its metadata. |

### Limitations

- Input files are limited to 5 GB. For larger volumes, split into multiple batch jobs.
- Input files are capped at 2 million lines. Jobs that exceed this limit transition to `validation_failed` status and create no payments. Split larger workloads into multiple batch jobs of at most 2 million lines each and submit them sequentially—wait for one job to finish before you create the next. Running several large batch jobs concurrently can be slower and less reliable than running the same work as sequential jobs. If you need more capacity than this, contact [Stripe support](https://support.stripe.com/contact).
- The upload URL expires 5 minutes after job creation. If it expires, the job transitions to `upload_timeout` and you must create a new one.
- All lines in the file target the same endpoint (`/v2/payments/off_session_payments`).
- Batch jobs have a maximum processing duration of 7 days. Jobs that exceed this limit transition to `timeout` status, with partial results available.
- Results are available for download for 30 days after the job completes.

## Upload the input file

After creating the batch job, upload your JSONL (newline-delimited JSON) input file to the presigned URL using a `PUT` request. The content type must be `application/jsonlines`:

```curl
curl {UPLOAD_URL} \
  -X PUT \
  -T input.jsonl \
  -H "Content-Type: application/jsonlines"
```

After the upload completes, Stripe automatically starts processing. There’s no separate start step.

### Input file format

The file must be UTF-8 encoded JSONL (newline-delimited JSON). Each line is a separate JSON object representing one off-session payment to create. Results aren’t returned in input order, so choose a stable `id` that you can join back to your source data.

| Field | Required | Description |
| --- | --- | --- |
| `id` | Yes | A unique identifier for this request within the file. Use it to match results back to the original input. Must match `/^[A-Za-z0-9_-]+$/`. This is a correlation key only. It doesn’t provide idempotency or deduplication (see [Retrying jobs](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#retrying-jobs)). |
| `params` | Yes | The request body for `POST /v2/payments/off_session_payments`. See below for required fields. |
| `context` | No | A connected account ID. Use this to create the payment on behalf of a connected account. |

The `params` object for each line accepts the same fields as a direct call to `POST /v2/payments/off_session_payments`. For the saved-card examples below, provide `raw_amount`, `customer`, `payment_method`, `retries.enabled`, and `payment_method_options.card.stored_credential_usage`. For itemized payments, use `items` instead of `raw_amount`.

```text
{"id": "req_001", "params": {"raw_amount": {"amount": {"value": 2999, "currency": "usd"}}, "customer": "cus_1AbCdEfGhIjKlMn", "payment_method": "pm_1AbCdEfGhIjKlMn", "retries": {"enabled": false}, "payment_method_options": {"card": {"stored_credential_usage": "recurring"}}}}
{"id": "req_002", "params": {"raw_amount": {"amount": {"value": 999, "currency": "usd"}}, "customer": "cus_2BcDeFgHiJkLmNo", "payment_method": "pm_2BcDeFgHiJkLmNo", "retries": {"enabled": true}, "payment_method_options": {"card": {"stored_credential_usage": "recurring"}}}}
{"id": "req_003", "params": {"raw_amount": {"amount": {"value": 4999, "currency": "usd"}}, "customer": "cus_3CdEfGhIjKlMnOp", "payment_method": "pm_3CdEfGhIjKlMnOp", "retries": {"enabled": false}, "payment_method_options": {"card": {"stored_credential_usage": "unscheduled"}}, "description": "Annual membership renewal", "metadata": {"invoice_id": "inv_2026_q2"}}}
```

### Retrying jobs

The `id` field is a correlation key for matching results to requests. It doesn’t provide idempotency or prevent duplicate payments. Submitting the same input file as a new batch job can create duplicate off-session payments, even if you reuse the same line IDs.

Before resubmitting, reconcile each input line with the results file and your payment records. Exclude every line that already created an `OffSessionPayment`, including payments awaiting retries or bank processing. A failed authorization doesn’t mean creation failed: Stripe can continue retrying that existing payment after the batch completes.

Only resubmit lines you confirm didn’t create a payment, after correcting any request errors. If a result is missing or ambiguous, resolve whether a payment exists before creating a replacement. Don’t replay the entire file to recover a partially completed job.

### Validation

When `skip_validation` is `false`, Stripe checks the JSONL input and request envelopes before processing any requests. This includes required envelope fields and API versions. If validation fails, the job transitions to `validation_failed` and Stripe creates no off-session payment objects. The batch job object includes details about the first error found. Fix the input file and create a new batch job.

Stripe validates Off-Session Payments body parameters when it executes each request. Parameter errors appear as per-line errors in the results file, and other lines can still create payments. [Test with a small sandbox batch](https://docs.stripe.com/batch-api/best-practices.md#test-with-a-small-batch-first) before submitting a large batch.

When `skip_validation` is `true`, Stripe skips pre-validation and begins processing after upload. Files that exceed the line limit still fail with `validation_failed` before Stripe processes any requests. Per-line errors appear in the results file.

## Monitor job status

You can monitor the batch job by polling the retrieve endpoint or by listening for webhook events.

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
      "success_count": "45",
      "failure_count": "2"
    }
  }
}
```

### Job lifecycle

| Status | Description |
| --- | --- |
| `ready_for_upload` | Waiting for the input file. |
| `validating` | File uploaded, Stripe is validating it. Skipped when `skip_validation` is `true`. |
| `in_progress` | Stripe is creating off-session payment objects. |
| `complete` | All lines have been processed. Results are available for download. |
| `cancelling` | Cancellation requested. Stripe is finishing in-flight requests. |
| `canceled` | The job was canceled. Partial results might be available. |
| `validation_failed` | The input file contains errors, or exceeds the 2 million line limit. No payments were created. |
| `batch_failed` | An unexpected error occurred during processing. |
| `upload_timeout` | The upload URL expired before the file was uploaded. Create a new batch job. |
| `timeout` | The job exceeded the 7-day processing limit. Partial results might be available. |

### Webhook events

Batch jobs emit v2 thin events for every lifecycle transition. These require a [v2 event destination](https://docs.stripe.com/events/how-events-work.md#thin-events) and aren’t delivered to v1 webhook endpoints.

Before processing events, [verify webhook signatures](https://docs.stripe.com/events/set-up-events.md#signature-checking) using the signing secret for your v2 event destination.

The `complete` status maps to the `v2.core.batch_job.completed` event, and the `canceled` status maps to the `v2.core.batch_job.canceled` event.

| Event | Description |
| --- | --- |
| `v2.core.batch_job.created` | A batch job was created. |
| `v2.core.batch_job.ready_for_upload` | The batch job is ready for file upload. |
| `v2.core.batch_job.validating` | File upload complete, validation in progress. |
| `v2.core.batch_job.validation_failed` | Input file validation failed. |
| `v2.core.batch_job.completed` | All lines have been processed (corresponds to `complete` status). |
| `v2.core.batch_job.batch_failed` | The batch job failed unexpectedly. |
| `v2.core.batch_job.canceled` | The batch job was canceled (corresponds to `canceled` status). |
| `v2.core.batch_job.timeout` | The job exceeded the 7-day processing limit. |
| `v2.core.batch_job.upload_timeout` | The upload URL expired before the file was uploaded. |
| `v2.core.batch_job.updated` | Job status or progress changed. |

### Payment authorization events

Stripe performs the first authorization attempt for each off-session payment while processing its batch line. The batch job reaches `complete` after Stripe finishes processing every line, including these initial attempts. If an initial attempt fails and the payment is eligible for retries, Stripe performs those retries asynchronously, independently of the batch job lifecycle. Retries can continue after the batch job completes.

Continue listening for the following events on your v2 event destination to track retries and final payment outcomes:

> #### Track final payment outcomes
> 
> The batch job reaching `complete` means every initial authorization attempt finished. It doesn’t mean every payment succeeded or reached a final state. Payments with scheduled retries continue through their authorization lifecycle independently of the batch job. Track their final outcomes through `v2.payments.off_session_payment.*` events on your v2 event destination.

| Event | Meaning |
| --- | --- |
| `v2.payments.off_session_payment.succeeded` | The payment authorized successfully. |
| `v2.payments.off_session_payment.attempt_failed` | An authorization attempt failed. Stripe might retry based on your retry strategy. |
| `v2.payments.off_session_payment.failed` | The payment reached a terminal failure state. |

See [How Off-session payments work](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#listen-for-events) for details on handling these events.

## Download the results

When a batch job reaches a terminal state with results (`complete`, `canceled`, `timeout`, or `validation_failed`), the `status_details` field includes a presigned download URL. The following example shows the `complete` state:

```json
{
  "status": "complete",
  "status_details": {
    "complete": {
      "success_count": "98",
      "failure_count": "2",
      "output_file": {
        "content_type": "application/jsonlines",
        "size": "8514",
        "download_url": {
          "expires_at": "2026-04-29T20:55:31.000Z",
          "url": "https://stripeusercontent.com/files/download/..."
        }
      }
    }
  }
}
```

The download URL is at `status_details.<status>.output_file.download_url.url`, where `<status>` is the terminal status (`complete`, `canceled`, `timeout`, or `validation_failed`). Results are available for download for 30 days after the job completes.

If a job reaches `batch_failed`, download the partial results from `status_details.batch_failed.partial_output_file.download_url.url` if `partial_output_file` is present. This field can be absent even if some requests executed and created payments. If partial results aren’t available, contact [Stripe support](https://support.stripe.com/contact) for help recovering the results. In either case, reconcile existing payments before [resubmitting any lines](https://docs.stripe.com/payments/off-session-payments/batch-payments.md#retrying-jobs). Only resubmit lines you confirm didn’t create a payment.

### Results file format

The output file uses JSONL format (one JSON object per line). Each line contains:

| Field | Description |
| --- | --- |
| `id` | The input-line ID from your file. Use this to correlate results with your original requests. |
| `response` | The full API response. Contains the off-session payment object on success, or an error object on failure. |
| `status` | The HTTP status code for that line item (`200` for success, or an error code for failed requests). |

Results aren’t returned in the same order as the input file. Use the `id` field to match each result to its corresponding request.

An HTTP `200` result means the create request succeeded; it doesn’t necessarily mean the payment succeeded. The returned `OffSessionPayment` is a snapshot after its initial authorization attempt. Later retries can change its status without changing the results file. Track the current status through events and by retrieving the payment. The following example shows a payment with `status: "succeeded"`:

```json
{
  "id": "req_001",
  "response": {
    "id": "osp_test_1AbCdEfGhIjKlMn",
    "object": "v2.payments.off_session_payment",
    "customer": "cus_1AbCdEfGhIjKlMn",
    "payment_method": "pm_1AbCdEfGhIjKlMn",
    "status": "succeeded",
    "amount_total": {
      "value": 2999,
      "currency": "usd"
    },
    "currency": "usd",
    "total_details": null,
    "retries": {
      "enabled": false,
      "attempts": 1
    }
  },
  "status": 200
}
```

Failed lines return an error object:

```json
{
  "id": "req_003",
  "response": {
    "error": {
      "message": "No such payment method: pm_3CdEfGhIjKlMnOp",
      "type": "invalid_request_error",
      "code": "resource_missing"
    }
  },
  "status": 400
}
```

## Cancel a batch job

To cancel a batch job that hasn’t completed yet:

```curl
curl -X POST https://api.stripe.com/v2/core/batch_jobs/batchv2_AbCdEfGhIjKlMnOpQrStUvWxYz/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Cancellation is asynchronous. The job first transitions to `cancelling` while in-flight requests finish, then to `canceled`. Off-session payment objects that were already created before cancellation continue through their authorization lifecycle normally.

## Use with Connect

To create off-session payments on behalf of connected accounts, set the `context` field on individual input lines to the connected account ID. The `customer` and `payment_method` in that line must exist on the specified connected account.

```text
{"id": "req_001", "context": "acct_1AbCdEfGhIjKlMn", "params": {"raw_amount": {"amount": {"value": 1000, "currency": "usd"}}, "customer": "cus_1AbCdEfGhIjKlMn", "payment_method": "pm_1AbCdEfGhIjKlMn", "retries": {"enabled": false}, "payment_method_options": {"card": {"stored_credential_usage": "recurring"}}}}
{"id": "req_002", "context": "acct_2BcDeFgHiJkLmNo", "params": {"raw_amount": {"amount": {"value": 2500, "currency": "usd"}}, "customer": "cus_2BcDeFgHiJkLmNo", "payment_method": "pm_2BcDeFgHiJkLmNo", "retries": {"enabled": false}, "payment_method_options": {"card": {"stored_credential_usage": "recurring"}}}}
{"id": "req_003", "params": {"raw_amount": {"amount": {"value": 500, "currency": "usd"}}, "customer": "cus_3CdEfGhIjKlMnOp", "payment_method": "pm_3CdEfGhIjKlMnOp", "retries": {"enabled": false}, "payment_method_options": {"card": {"stored_credential_usage": "unscheduled"}}}}
```

Lines without `context` run as the platform account. Lines with `context` run as the specified connected account. You can mix both in the same input file.

## See also

- [Batch Jobs API reference](https://docs.stripe.com/api/v2/core/batch-jobs/object.md?api-version=preview)
- [How Off-Session Payments work](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md)
- [Smart Retries on Off-session payments](https://docs.stripe.com/payments/off-session-payments/smart-retries.md)

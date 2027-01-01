<!-- Source URL: https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Off-Session Payments work

Learn how to build an integration with the Off-Session Payments API.

## Before you begin

- Your integration must use [Stripe API v2](https://docs.stripe.com/api-v2-overview.md), which uses JSON encoding (application/json) for requests and responses. Use API version `2026-12-16.preview` or later.
- You can charge saved cards, including cards saved with Apple Pay or Google Pay. For direct debits, you can use ACH, SEPA, Bacs, Australia BECS, or New Zealand BECS.
- Create a customer and save a payment method for off-session use before creating a payment. You can use [Checkout Sessions](https://docs.stripe.com/payments/checkout/save-and-reuse.md) or an integration with [Setup Intents](https://docs.stripe.com/payments/save-and-reuse.md). Attach the saved payment method to the customer you pass in the request.
- Collect the customer’s [consent to future off-session payments](https://docs.stripe.com/payments/off-session-payments.md#compliance).

> #### Connect support
> 
> If you use Connect, the Off-Session Payments API supports only [direct charges](https://docs.stripe.com/connect/direct-charges.md).

## Register an event destination [Server-side]

Because authorizations run asynchronously, you need a v2 event destination to receive webhook notifications about payment state changes. Responses to create requests alone don’t carry final payment outcomes. This v2 API requires a separate setup from your existing v1 webhook integrations. Learn how to [set up event destinations](https://docs.stripe.com/events/set-up-events.md).

Use an HTTPS endpoint and [verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events. Use the signing secret for this v2 event destination, which differs from the secret for your existing v1 webhook endpoint.

```curl
curl -X POST https://api.stripe.com/v2/core/event_destinations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "name": "Off-Session Payments Events",
    "enabled_events": [
        "v2.payments.off_session_payment.created",
        "v2.payments.off_session_payment.attempt_failed",
        "v2.payments.off_session_payment.attempt_started",
        "v2.payments.off_session_payment.succeeded",
        "v2.payments.off_session_payment.canceled",
        "v2.payments.off_session_payment.failed",
        "v2.payments.off_session_payment.paused",
        "v2.payments.off_session_payment.resumed"
    ],
    "type": "webhook_endpoint",
    "event_payload": "thin",
    "webhook_endpoint": {
        "url": "https://example.com/webhook"
    }
  }'
```

The following events are available for off-session payments:

| Event | Description |
| --- | --- |
| `v2.payments.off_session_payment.created` | Sent immediately following a successful request to the Off-Session Payments create endpoint. |
| `v2.payments.off_session_payment.attempt_started` | Sent whenever Stripe initiates an asynchronous attempt at authorization, whether it’s a retry or an initial authorization. |
| `v2.payments.off_session_payment.attempt_failed` | Sent after an authorization attempt fails, and there are still retries remaining on the retry schedule configured for Smart Retries. |
| `v2.payments.off_session_payment.succeeded` | Sent when the payment succeeds. |
| `v2.payments.off_session_payment.failed` | Sent after a failed authorization attempt when there are no retries remaining, or if the failure isn’t retryable based on the [decline code](https://docs.stripe.com/declines/codes.md). |
| `v2.payments.off_session_payment.canceled` | Sent when Stripe cancels the off-session payment. |
| `v2.payments.off_session_payment.paused` | Sent immediately after a successful call to the pause endpoint. |
| `v2.payments.off_session_payment.resumed` | Sent immediately after a successful call to the resume endpoint. |

## Create an off-session payment [Server-side]

Pass the customer and payment method that you saved earlier, along with the desired amount and currency:

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "raw_amount": {
        "amount": {
            "value": 1000,
            "currency": "usd"
        }
    },
    "customer": "cus_123",
    "payment_method": "pm_123",
    "retries": {
        "enabled": true
    },
    "payment_method_options": {
        "card": {
            "stored_credential_usage": "recurring"
        }
    }
  }'
```

For card payments, set `payment_method_options.card.stored_credential_usage` to `recurring` for payments on a regular schedule or `unscheduled` for payments without a fixed schedule. This parameter classifies how you use the saved card; it doesn’t schedule future payments. Omit it for non-card payments.

Example `OffSessionPayment` response:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": null,
  "latest_payment_attempt_record": null,
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": null,
  "statement_descriptor_suffix": null,
  "status": "pending_initial_attempt",
  "test_clock": null,
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 0
  }
}
```

### Choose an amount or itemize the payment

Provide either `raw_amount` or `items`. A raw amount specifies the final amount and currency. To charge for Stripe Prices, pass `items`. Itemized payments accept one-time Prices, excluding Prices with a custom unit amount. Recurring Prices aren’t supported. If you use items, you can enable Stripe Tax with `automatic_tax.enabled`.

To create an itemized payment directly on a connected account, use the `Stripe-Context` header. Itemized payments don’t support application fees, destination transfers, or setting `on_behalf_of`.

Before enabling automatic tax, [set up Stripe Tax](https://docs.stripe.com/tax/set-up.md) with your business address. Make sure Stripe can determine the [customer’s tax location](https://docs.stripe.com/tax/customer-locations.md) and resolve the [product tax codes and price tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md) from your settings or the items you use.

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "items": [
        {
            "type": "one_time_price",
            "one_time_price": {
                "items": [
                    {
                        "price": "price_123",
                        "quantity": 1
                    }
                ]
            }
        }
    ],
    "automatic_tax": {
        "enabled": true
    },
    "customer": "cus_123",
    "payment_method": "pm_123",
    "payment_method_options": {
        "card": {
            "stored_credential_usage": "recurring"
        }
    },
    "retries": {
        "enabled": true
    }
  }'
```

The response includes `amount_total` and `currency`. For itemized payments, read the subtotal and calculated tax in `total_details`.

If you use an Accounts v2 customer, pass its ID in `customer_account` instead of `customer`. Use a payment method attached to that customer account.

To defer a payment, specify `target_date` in YYYY-MM-DD format. The date must be 3–15 calendar days in the future, inclusive. For cards, Stripe schedules the initial authorization for that date. Bank-debit processing can begin earlier, depending on the payment method’s processing timeline. The target date doesn’t guarantee when funds become available.

## Listen for events [Server-side]

Stripe authorizes the payment asynchronously after responding to your create request. The timing depends on the payment method and any deferred-payment configuration. Stripe sends events to your event destination as the payment progresses.

Bank-debit payments have an asynchronous lifecycle. An ACH or SEPA Direct Debit payment can remain in `pending_initial_attempt` until Stripe submits it to the payment network, then move to `processing`. Submission doesn’t mean the payment succeeded. Stripe sends `v2.payments.off_session_payment.succeeded` after the bank-debit payment is guaranteed, or handles a failure according to its retry policy. Processing times differ by payment method, and a successful payment can still be returned or disputed later.

### On successful authorization

You receive a `v2.payments.off_session_payment.succeeded` event. The payload contains the ID of the `OffSessionPayment` object, which you can retrieve with the API.

Example `v2.payments.off_session_payment.succeeded` event (excerpt):

```json
{
  "id": "evt_test_12345abc",
  "object": "v2.core.event",
  "context": null,
  "created": "2025-05-15T16:09:36.153Z",
  "reason": null,
  "related_object": {
    "id": "osp_test_123456abcedf",
    "type": "v2.payments.off_session_payment",
    "url": "/v2/payments/off_session_payments/osp_test_123456abcedf"
  },
  "type": "v2.payments.off_session_payment.succeeded",
  "livemode": false
}
```

```curl
curl https://api.stripe.com/v2/payments/off_session_payments/osp_test_12345abc \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Example `OffSessionPayment` response:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": null,
  "latest_payment_attempt_record": "par_test_abc123",
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": "pr_test_abc123",
  "statement_descriptor": "Subscription PLUS",
  "statement_descriptor_suffix": null,
  "status": "succeeded",
  "test_clock": "clock_12345abced",
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 1
  }
}
```

To learn more about the authorization, retrieve the `PaymentRecord` identified by the `OffSessionPayment` object’s `payment_record` property. It contains payment outcome data.

After you receive this event, you can move forward with fulfilling the customer’s order.

### On unsuccessful authorization

You receive an event `v2.payments.off_session_payment.attempt_failed`. The payload of the event contains the ID of the `OffSessionPayment` object, which you can then retrieve with the API:

```curl
curl https://api.stripe.com/v2/payments/off_session_payments/osp_xxxxx \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Example `OffSessionPayment` response:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": null,
  "latest_payment_attempt_record": "par_test_abc123",
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": "pr_test_abc123",
  "statement_descriptor": "Subscription PLUS",
  "statement_descriptor_suffix": null,
  "status": "pending_retry",
  "test_clock": "clock_12345abced",
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 1
  }
}
```

To find out why the payment attempt failed, use a [preview API version](https://docs.stripe.com/api/versioning.md) to retrieve the `PaymentRecord` with the ID in `payment_record`. Then check the record’s `failure_details` field.

Continue to listen for events on this `OffSessionPayment` object while Stripe handles eligible retries according to your configured policy.

## Handle terminal states [Server-side]

You receive a `v2.payments.off_session_payment.failed` event when the payment fails and Stripe doesn’t retry it. Use the ID in the event to retrieve the `OffSessionPayment` and read its `failure_reason`.

```curl
curl https://api.stripe.com/v2/payments/off_session_payments/osp_xxxxx \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Example `OffSessionPayment` response:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": "retries_exhausted",
  "latest_payment_attempt_record": "par_test_abc123",
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": "pr_test_abc123",
  "statement_descriptor_suffix": null,
  "status": "failed",
  "test_clock": "clock_12345abced",
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 5
  }
}
```

Stripe makes no further authorization attempts after a payment reaches a terminal status. You can still retrieve the payment. You can also update its metadata or description. The `failure_reason` property indicates why the payment failed:

- `retries_exhausted`: Stripe attempted all scheduled retries without success.
- `exceeded_retry_window`: The retry window expired while the payment had `paused` status.
- `no_valid_payment_method`: The customer no longer has the payment method, the underlying card no longer exists, or the attached mandate is inactive.
- `customer_invalid`: The customer no longer exists.
- `payment_method_currency_invalid`: The payment method doesn’t support the payment currency.
- `rejected_by_partner`: The payment partner rejected the payment, or an unrecoverable processing error prevented authorization.

If you need to bring the customer back on-session to collect payment, use the Payment Intents API or Checkout Sessions API.

## Optional: Pause and resume a payment [Server-side]

If you want to temporarily stop retries for a payment in `pending_retry` status, you can pause it. Pausing halts all scheduled retries until you explicitly resume the payment.

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments/osp_test_123456abcedf/pause \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

To resume retries, call the resume endpoint:

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments/osp_test_123456abcedf/resume \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

A paused payment has `status: "paused"`. If the payment’s retry window elapses while it is paused, the payment transitions to `status: "failed"` with `failure_reason: "exceeded_retry_window"`.

## Optional: Cancel an off-session payment [Server-side]

You can cancel a payment in `pending_initial_attempt`, `pending_retry`, or `paused` status. Cancellation can fail if authorization starts or completes before Stripe processes your request. You can’t cancel a payment in `processing` or a terminal status. Cancellation doesn’t refund a successful payment; use your existing refund integration separately.

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments/osp_test_123456abcedf/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Example `OffSessionPayment` response:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": null,
  "latest_payment_attempt_record": "par_test_abc123",
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": "pr_test_abc123",
  "statement_descriptor": "Subscription PLUS",
  "statement_descriptor_suffix": null,
  "status": "canceled",
  "test_clock": "clock_12345abced",
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 1
  }
}
```

## Optional: Update an off-session payment [Server-side]

Update a payment’s description or metadata by passing its ID.

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments/osp_test_123456abcedf \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "description": "Monthly service charge"
  }'
```

## Optional: List off-session payments [Server-side]

List payments for your account. If the response has a `next_page_url`, use it to fetch the next page.

```curl
curl -G https://api.stripe.com/v2/payments/off_session_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d limit=10
```

## Handle idempotency 

Send an `Idempotency-Key` header with your Off-Session Payments API requests. Use a unique key for each new operation, and reuse that key if you retry the same request. See [API v2 idempotency](https://docs.stripe.com/api-v2-overview.md#idempotency).

If a pause, resume, or cancel request times out or you don’t receive a response, retrieve the payment and check its status before retrying. The operation might have succeeded. Repeating an operation that already succeeded can fail because the payment’s status no longer allows it, even with the same idempotency key. Use the payment’s current status to decide what to do next.

These request retries recover from uncertain API responses. Smart Retries handles authorization retries on an existing payment.

## Payment Records and Payment Attempt Records 

A `PaymentRecord` represents an individual payment and includes its attempts and outcomes. It’s the primary reference point for understanding the lifecycle and status of a payment.

Learn more about the [Payment Records API](https://docs.stripe.com/payments/payment-records.md#understand-the-state-of-your-payments) in our integration guide.

## Configure Smart Retries 

Go to the [Payment retries](https://dashboard.stripe.com/settings/payment-retries) page in your Dashboard to customize your Smart Retries configuration.

Select the Smart Retry policy, and set your desired retry frequency and duration. Smart Retries automatically determines the best times to retry within the parameters you specify. You can configure the Smart Retry policy to retry 4-8 times over intervals that you can configure from 1 week up to 2 months.

Smart Retries decides when to retry a payment within the retry window you configure. Because the time of the next retry isn’t known in advance, the Off-Session Payments API doesn’t provide a next-retry timestamp. To track retries, [listen for events](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#listen-for-events).

Smart Retries applies only to off-session payments created with `retries.enabled` set to `true`.

## Testing in a sandbox 

To test your integration without moving real money, use a [sandbox](https://docs.stripe.com/sandboxes.md). After you set up a sandbox, use its secret key to [create an off-session payment](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#create-off-session-payment).

To test Smart Retries, associate a [test clock](https://docs.stripe.com/billing/testing.md#test-clocks) with the `OffSessionPayment` when you create it:

- Pass the clock ID in the `test_clock` parameter, as shown in the following example.
- Alternatively, omit `test_clock` to inherit the clock already attached to the `Customer`.

An explicit `test_clock` takes precedence over the customer’s clock. Attaching a clock to the `Customer` later doesn’t update existing off-session payments.

> Off-session payments use the test clock to schedule payment attempts, including the first attempt if you set `target_date`. The Dashboard might show actual payment timestamps instead of simulated timestamps.

Before you create the off-session payment, check the retry period in your [Smart Retries configuration](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#smart-retries-configuration). Use a separate clock without subscriptions or other recurring objects that limit how far you can advance.

After the initial authorization fails and the payment reaches `pending_retry`:

1. [Advance the clock](https://docs.stripe.com/api/test_clocks/advance.md) by your configured retry period. For example, if your policy retries payments for 14 days, set `frozen_time` to the clock’s current `frozen_time` plus `1209600` seconds.
2. Wait for the clock’s status to return to `ready`. The clock processes scheduled retries as it advances, so you don’t need to advance to each retry time separately.
3. Retrieve the off-session payment, check its status, and confirm that `retries.attempts` increased.

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "raw_amount": {
        "amount": {
            "value": 1000,
            "currency": "usd"
        }
    },
    "customer": "cus_123",
    "payment_method": "pm_123",
    "retries": {
        "enabled": true
    },
    "payment_method_options": {
        "card": {
            "stored_credential_usage": "recurring"
        }
    },
    "test_clock": "clock_123"
  }'
```

Example `OffSessionPayment` response in a sandbox using a test clock:

```json
{
  "id": "osp_test_123456abcedf",
  "object": "v2.payments.off_session_payment",
  "created": "2025-05-15T16:09:26.693838357Z",
  "customer": "cus_abc123",
  "description": null,
  "failure_reason": null,
  "latest_payment_attempt_record": null,
  "livemode": false,
  "metadata": {},
  "payment_method": "pm_abc123",
  "payment_record": null,
  "statement_descriptor_suffix": null,
  "status": "pending_initial_attempt",
  "test_clock": "clock_12345abcefd",
  "amount_total": {
    "value": 1000,
    "currency": "usd"
  },
  "currency": "usd",
  "total_details": null,
  "retries": {
    "enabled": true,
    "attempts": 0
  }
}
```

## Test payment methods 

Go to [test cards](https://docs.stripe.com/testing.md) to see card numbers you can use for testing. The Off-Session Payments API also supports special test payment methods that simulate a failed authorization followed by a successful retry:

- Use `pm_osp_decline_then_succeed` as the `payment_method` parameter to simulate a card decline followed by a successful retry.
- Use `pm_osp_usBankAccount_decline_then_succeed` as the `payment_method` parameter to simulate a US bank account insufficient-funds failure followed by a successful retry. The debit payment remains pending until its network submission event and succeeds only after its guarantee event.

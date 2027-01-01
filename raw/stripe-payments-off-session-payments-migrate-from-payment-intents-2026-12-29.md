<!-- Source URL: https://docs.stripe.com/payments/off-session-payments/migrate-from-payment-intents -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate from Payment Intents to the Off-Session Payments API

Update your recurring and unscheduled off-session payment integration to use the Off-Session Payments API.

Use the Off-Session Payments API instead of creating off-session `PaymentIntent` objects with `off_session=true` for recurring and unscheduled business-initiated transactions. The Off-Session Payments API provides retries for failed payments, asynchronous authorization, and a dedicated payment lifecycle with granular event notifications.

Use this guide if you have a direct Payments integration that currently creates off-session `PaymentIntent` objects with `off_session=true`. If you use Stripe Billing subscriptions and invoices, this guide doesn’t apply.

> The Off-Session Payments API is a v2 API. Use API version `2026-12-16.preview` or later. Requests follow the v2 request and response format. See the [v2 API overview](https://docs.stripe.com/api-v2-overview.md) for details about v2 conventions.

## What stays the same

Use [Checkout Sessions](https://docs.stripe.com/payments/checkout.md) to collect and save payment methods while the customer is present. If you manage the payment flow directly, you can continue using Payment Intents or Setup Intents.

- Use the [Setup Intents API](https://docs.stripe.com/api/setup_intents.md) with `usage=off_session` to save a payment method without an initial charge. For example, use it to collect a payment method for future use without charging the customer.

- Use the [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) with `setup_future_usage=off_session` to charge a customer and save their payment method at the same time.

In both cases, the on-session step can perform required customer authentication up front, which helps later off-session charges proceed without customer interaction. However, issuers can still decline or require additional authentication for a later off-session payment. Your on-session payment method collection and authentication flow doesn’t change.

For attempts processed by Stripe that create a [Charge](https://docs.stripe.com/api/charges.md), your existing refund, dispute, reconciliation, and balance reporting workflows based on `Charge` objects continue to apply. Attempts routed to other processors through Orchestration use `PaymentRecord` and `PaymentAttemptRecord` objects instead of Stripe `Charge` objects. For payment lifecycle handling, move from `payment_intent.*` events to the new `v2.payments.off_session_payment.*` events described in [Update your webhook handling](https://docs.stripe.com/payments/off-session-payments/migrate-from-payment-intents.md#update-your-webhook-handling).

- Your existing refund and dispute webhook handlers, such as those for `charge.refunded` and `charge.dispute.created`, continue to work.

- Balance Transactions linked to the `Charge` object continue to work for payout and balance reporting.

## What changes

The biggest integration change is that the API response no longer returns authorization results synchronously. The off-session charge moves from `POST /v1/payment_intents` with `off_session=true` to `POST /v2/payments/off_session_payments`. The key differences are:

- **Automatic capture**: Off-Session Payments doesn’t support manual capture. If you need to authorize a payment and capture it later, use Payment Intents with `capture_method=manual`.

- **Asynchronous authorization**: The v2 API returns immediately with a `pending_initial_attempt` status. The authorization result arrives in a webhook event, not in the API response.

- **Built-in retries**: Failed authorizations are automatically retried according to your configured retry strategy. You don’t need to implement retry logic yourself.

- **Dedicated event type**: A new set of `v2.payments.off_session_payment.*` events replaces `payment_intent.payment_failed` for off-session retry workflows.

- **API version**: Use API version `2026-12-16.preview` or later and set `Content-Type: application/json`. If you use a Stripe SDK, see the [public preview release channel](https://docs.stripe.com/sdks/versioning.md#public-preview-release-channel) for version configuration. The SDK sets the content type automatically.

- **Amount format**: Pass the amount and currency together in `raw_amount.amount`, or pass `items` to charge for Stripe Prices.

## Set up event destinations

The Off-Session Payments API uses v2 events, which always use thin payloads. This requires a separate event destination from your existing v1 webhooks. Each event destination has its own signing secret, so update your webhook signature verification to use the signing secret for your v2 destination. See [Migrate from snapshot to thin events](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md) for details.

Set up a v2 event destination before you migrate:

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

Learn how to [set up event destinations](https://docs.stripe.com/events/set-up-events.md).

## Replace the off-session Payment Intents API with the Off-Session Payments API

Replace your off-session `POST /v1/payment_intents` request, which used `off_session=true`, with a `POST /v2/payments/off_session_payments` request.

### Payment Intents with off_session=true

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=10000 \
  -d currency=usd \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d confirm=true \
  -d off_session=true \
  -d description=Example
```

### Off-Session Payments API

```curl
curl -X POST https://api.stripe.com/v2/payments/off_session_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "raw_amount": {
        "amount": {
            "value": 10000,
            "currency": "usd"
        }
    },
    "customer": "cus_123",
    "payment_method": "pm_123",
    "description": "Example",
    "retries": {
        "enabled": false
    },
    "payment_method_options": {
        "card": {
            "stored_credential_usage": "recurring"
        }
    }
  }'
```

The v2 API returns a `pending_initial_attempt` status immediately. The authorization result arrives asynchronously as a webhook event.

- For saved cards, set `payment_method_options.card.stored_credential_usage` to `recurring` for regular payments or `unscheduled` for payments without a fixed schedule.

- Set `retries.enabled` to `true` to retry eligible failures, or `false` to disable retries.

Send an `Idempotency-Key` header when you create a payment. If you retry the same operation within 30 days, use the same key, API, and account or sandbox. For a successful operation, Stripe avoids creating a duplicate payment and can return an updated response. See [API v2 idempotency](https://docs.stripe.com/api-v2-overview.md#idempotency).

## Update your webhook handling

For off-session payment lifecycle handling, replace your `payment_intent.succeeded` and `payment_intent.payment_failed` handlers with the corresponding `v2.payments.off_session_payment.*` events. The v2 API also introduces a terminal failure state and built-in automatic retries that have no equivalent in the Payment Intents API.

### Payment Intents events

```
payment_intent.succeeded
payment_intent.payment_failed
```

### Off-Session Payments events

```
v2.payments.off_session_payment.succeeded
v2.payments.off_session_payment.attempt_failed
v2.payments.off_session_payment.failed
```

The new events have distinct meanings:

| Payment Intents event | Off-Session Payments event | Meaning |
| --- | --- | --- |
| `payment_intent.succeeded` | `v2.payments.off_session_payment.succeeded` | The payment completed successfully. |
| `payment_intent.payment_failed`. The `PaymentIntent` moves to `requires_payment_method` status. Automatic retries aren’t available. You must implement retry logic yourself. | `v2.payments.off_session_payment.attempt_failed` | A single authorization attempt failed. Stripe might retry automatically based on your retry strategy. |
| Not available. Payment Intents has no terminal failure state for off-session payments. A failed `PaymentIntent` remains in `requires_payment_method` indefinitely. | `v2.payments.off_session_payment.failed` | The off-session payment reached a terminal failure state. Retries are exhausted or no longer possible. |

Because v2 events always use thin payloads, the event contains a `related_object` with the off-session payment ID. Fetch the full object to get payment details:

```curl
curl https://api.stripe.com/v2/payments/off_session_payments/osp_test_12345abc \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

The `payment_record` property on the `OffSessionPayment` object contains the ID of its associated `PaymentRecord`, when available. That record contains payment outcome data. See [Payment Records](https://docs.stripe.com/payments/payment-records.md) for details.

To find the `Charge` ID associated with a payment attempt, fetch the `PaymentAttemptRecord` from the off-session payment object. The `Charge` ID is available in `processor_details.stripe.charge` on the `PaymentAttemptRecord` when your account has access to that property and the attempt created a `Charge`.

## Parameter mapping

Use this table to translate your existing Payment Intents parameters to the Off-Session Payments API.

| Payment Intents parameter | Off-Session Payments parameter | Notes |
| --- | --- | --- |
| `amount` | `raw_amount.amount.value` | For raw-amount payments, pass the amount in the smallest currency unit. |
| `currency` | `raw_amount.amount.currency` | For raw-amount payments, pass the currency inside `raw_amount.amount`. |
| `customer` | `customer` | Unchanged |
| `payment_method` | `payment_method` | Unchanged |
| `description` | `description` | Unchanged |
| `metadata` | `metadata` | Unchanged |
| `statement_descriptor_suffix` | `statement_descriptor_suffix` | Unchanged |
| `on_behalf_of` | `on_behalf_of` | Parameter name unchanged. Requires separate Off-Session Payments private preview access. Not supported with `items`. |
| `transfer_data` | `transfer_data` | Parameter name unchanged. Requires separate Off-Session Payments private preview access. Not supported with `items`. |
| `off_session=true` | Replaced by the v2 endpoint itself | The endpoint is inherently off-session; no parameter needed |
| `confirm=true` | Not applicable | Authorization is always asynchronous; no confirmation step |
| `payment_method_types` | Not applicable | Payment method type is inferred from the saved payment method |
| `confirmation_method` | Not applicable | All authorizations are asynchronous |
| `payment_method_options.card.stored_credential_usage` | `payment_method_options.card.stored_credential_usage` | For off-session card payments, set `recurring` or `unscheduled`. Off-Session Payments doesn’t accept `installment`. Omit this parameter for non-card payments. |
| Not applicable | `retries.enabled` | Required. Set to `true` to retry eligible failures or `false` to disable retries. |

## Test before migrating

Before migrating production traffic, validate your integration in the Stripe sandbox:

1. Set up your v2 event destination and verify webhook signature verification using the destination’s signing secret.
2. Create off-session payments in the sandbox and confirm your webhook handler receives and processes `v2.payments.off_session_payment.*` events.
3. Test both the `attempt_failed` and terminal `failed` paths to verify your retry and failure handling.

### Cut over production traffic

After your sandbox integration is working:

1. Choose a cutover point and record which payment obligations remain with your existing integration and which use Off-Session Payments.
2. Let existing Payment Intents and their retries finish under your existing integration. Keep the handlers and reconciliation for those payments active.
3. Route new payment obligations to Off-Session Payments. Exclude those obligations from your existing payment creation and retry jobs so both systems don’t collect the same payment.
4. Track each obligation’s `PaymentIntent` or `OffSessionPayment` ID, and reconcile its outcome before creating another payment for it. An idempotency key doesn’t deduplicate requests across the two APIs.
5. If you roll back, route future obligations back to your existing integration. Continue handling existing off-session payments and their retries. Before moving an unresolved obligation back, cancel its off-session payment if eligible and confirm the outcome. Don’t create a replacement while its outcome is uncertain.

## Next steps

- [How Off-Session Payments work](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md) — full integration guide including event handling and terminal states
- [Smart Retries on Off-Session Payments](https://docs.stripe.com/payments/off-session-payments/smart-retries.md) — configure retry strategies and schedules
- [Off-Session Payments API reference](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=preview) — complete parameter and response reference

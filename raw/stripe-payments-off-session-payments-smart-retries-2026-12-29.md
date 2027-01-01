<!-- Source URL: https://docs.stripe.com/payments/off-session-payments/smart-retries -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Smart Retries on Off-Session Payments

Learn how to use Smart Retries to automatically recover failed payments.

Payments can fail for several reasons, but many of those are recoverable. Stripe can automatically retry eligible failed payments for you to reduce involuntary churn. Configure retries on the [Payment Retries](https://dashboard.stripe.com/settings/payment-retries) page in your Dashboard.

### Interested in Smart Retries for Off-Session Payments?

Enter your email address below, and our team will contact you soon.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/off-session-payments/smart-retries" \
  -d '{"email": "EMAIL", "preview": "off_session_payments_private_preview"}'
```

## Smart Retries

Smart Retries uses AI to schedule retry attempts and maximize the likelihood of successful payment recovery. Instead of following a rigid schedule, Smart Retries analyzes signals such as:

- Payment method usage patterns across different devices
- Time-of-day payment success rates (for example, debit card transactions in some regions might have higher success rates at specific times).
- Card network processing patterns

The Smart Retries model continuously learns from transactions across the Stripe network and adapts to evolving payment behaviors. Smart Retries typically improves recovery rates compared to traditional rule-based retry logic.

To test retry behavior with a test clock, see [Testing in a sandbox](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#test-mode).

## Enable Smart Retries in the Dashboard

Go to the [Payment retries](https://dashboard.stripe.com/settings/payment-retries) page in your Dashboard and select Smart Retries.

You can set the Smart Retry policy to retry the payment a specific number of times within a time period: 1 week, 2 weeks, 3 weeks, 1 month, or 2 months. The recommended default is 8 tries within 2 weeks.

## Change your API integration to use retries

Set `retries.enabled` to `true` to let Stripe retry eligible failed payments. Set it to `false` when you don’t want Stripe to retry.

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

## Custom retry schedules

To opt out of AI-based retries, configure a custom retry schedule. You can configure up to three retry attempts per payment, with up to 9 days between attempts.

To use custom retry schedules, visit the [Payment retries](https://dashboard.stripe.com/settings/payment-retries) page and select **Custom retry schedule**.

When you create the off-session payment, set `retries.enabled` to `true` to use the configured schedule.

## Direct Debit payments

Stripe offers [heuristic retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries), which use rules Stripe derives from historical observations about bank account payments.

To enable retries for Direct Debit payments, go to the [Payment Retries](https://dashboard.stripe.com/settings/payment-retries) page in your Dashboard. Turn on retries for the payment methods you use.

When you create the off-session payment, pass a Direct Debit `PaymentMethod` and set `retries.enabled` to `true`.

## Webhook events

For both Smart Retries and custom retry schedules, Stripe reattempts the payment according to your specified retry strategy. Subscribe to the `v2.payments.off_session_payment.attempt_started` event to learn when Stripe makes these attempts.

On the `OffSessionPayment` object, `retries.attempts` is the number of authorization attempts. To find out why an attempt failed, use a [preview API version](https://docs.stripe.com/api/versioning.md) to retrieve the `PaymentRecord` with the ID in `payment_record`, then check its `failure_details` field.

When retries are still pending, the `OffSessionPayment` has a status of `pending_retry`. When the payment fails and Stripe doesn’t retry it, you receive a `v2.payments.off_session_payment.failed` event. This can happen on the first attempt if retries are disabled or the failure isn’t retryable. Retrieve the `OffSessionPayment` to read its `failure_reason`:

- `retries_exhausted`: Stripe attempted all scheduled retries without success.
- `exceeded_retry_window`: The retry window expired while the payment had `paused` status.
- `no_valid_payment_method`: The customer no longer has the payment method, the underlying card no longer exists, or the attached mandate is inactive.
- `customer_invalid`: The customer no longer exists.
- `payment_method_currency_invalid`: The payment method doesn’t support the payment currency.
- `rejected_by_partner`: The payment partner rejected the payment, or an unrecoverable processing error prevented authorization.

You can also manually pause a payment that is in `pending_retry` status to halt retries temporarily. See [Pause and resume a payment](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md#pause-resume) for details.

To implement this integration, set up event destinations for the required events, including:

- `v2.payments.off_session_payment.created`
- `v2.payments.off_session_payment.attempt_failed`
- `v2.payments.off_session_payment.succeeded`
- `v2.payments.off_session_payment.failed`
- `v2.payments.off_session_payment.paused`
- `v2.payments.off_session_payment.resumed`

## Hard decline codes

By default, Stripe doesn’t automatically retry a payment if the card issuer returns any of these hard-decline codes:

- `incorrect_number`
- `lost_card`
- `pickup_card`
- `stolen_card`
- `revocation_of_authorization`
- `revocation_of_all_authorizations`
- `authentication_required`
- `highest_risk_level`

To test hard declines such as `lost_card` and `stolen_card`, use the [decline test cards](https://docs.stripe.com/testing.md#declined-payments).

<!-- Source URL: https://docs.stripe.com/payments/off-session-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Off-Session Payments API

Create your own payment flow for recurring and unscheduled payments.

## How it works

With a single API request, you can initiate an off-session payment and let Stripe handle retries for you. With [Smart Retries](https://docs.stripe.com/payments/off-session-payments/smart-retries.md), you configure a retry strategy that uses AI inference to choose the best times to retry failed payments and increase the chance of success.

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

See the [Off-Session Payments API reference](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=preview) for details, or [integrate with Off-Session Payments](https://docs.stripe.com/payments/off-session-payments/integrate-with-off-session-payments.md).

## Compatible APIs

Use the Off-Session Payments API with payment details saved through [Stripe Checkout](https://docs.stripe.com/payments/checkout.md), the Checkout Sessions API, the Payment Intents API, or the Setup Intents API. Choose the API that works for your checkout flow and how you manage checkout logic.

- Use the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) to handle collection and setup of payment information with a prebuilt payment form that presents the customer’s complete checkout flow. With the Checkout Sessions API, you can save a payment method for future use [with a payment](https://docs.stripe.com/payments/checkout/save-during-payment.md?payment-ui=stripe-hosted#save-payment-method) or [without an initial payment](https://docs.stripe.com/payments/checkout/save-and-reuse.md). Build a [checkout page with the Checkout Sessions API](https://docs.stripe.com/payments/quickstart.md).

- Use the [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) to implement the payment step with your own checkout infrastructure and logic. Unlike the Checkout Sessions API, which requires line item details, you only pass in the final amount you want to charge. Use this to manually compute the final amount. Build an [advanced integration with the Payment Intents API](https://docs.stripe.com/payments/advanced.md).

- Use the [Setup Intents API](https://docs.stripe.com/api/setup_intents.md) to save a customer’s payment details without an initial payment. Use this when you want to onboard customers now, set them up for payments, and charge them in the future. Use this integration to set up recurring payments, or to create one-time payments with a final amount determined later, often after the customer receives your service. Build an [advanced integration with the Setup Intents API](https://docs.stripe.com/payments/save-and-reuse.md?payment-ui=elements).

## Compliance

You’re responsible for your compliance with all applicable laws, regulations, and network rules when saving a customer’s payment details. These requirements generally apply when you save a customer’s payment method for future use. This includes displaying the saved payment method during a future checkout or charging the customer when they’re not actively using your website or app. Add terms to your website or app that state how you plan to save payment method details and allow customers to opt in.

When you save a payment method, you can only use it for the specific usage you’ve included in your terms. Collect the customer’s explicit consent to save their payment method and charge it when they’re off-session. For example, include a checkbox with terms that explain both uses.

To charge a customer when they’re offline, make sure your terms include the following:

- The customer’s agreement to your initiating a payment or a series of payments on their behalf for specified transactions.
- The anticipated timing and frequency of payments (for example, if the charges are for scheduled installments, subscription payments, or unscheduled top-ups).
- How you determine the payment amount.
- Your cancellation policy, if the payment method is for a subscription service.

Make sure you keep a record of your customer’s written agreement to these terms.

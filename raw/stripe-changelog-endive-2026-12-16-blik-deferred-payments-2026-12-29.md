<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/blik-deferred-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds BLIK support for deferred payments in the Payment Element

## What’s new

Adds [BLIK](https://docs.stripe.com/payments/blik.md) support to the Payment Element when you [collect payment details](https://docs.stripe.com/payments/accept-a-payment-deferred.md) before creating a [PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.endive).

## Impact

To accept BLIK when you [finalize payments on the server](https://docs.stripe.com/payments/finalize-payments-on-the-server.md), use a [ConfirmationToken](https://docs.stripe.com/api/confirmation_tokens.md?api-version=2026-12-16.endive). BLIK isn’t supported in the [legacy server-side integration](https://docs.stripe.com/payments/finalize-payments-on-the-server-legacy.md) that uses `stripe.createPaymentMethod`.

## Related changes

- [Adds phone number collection to the Address Element in Checkout Sessions](https://docs.stripe.com/changelog/endive/2026-12-16/add-address-element-phone-collection-to-checkout.md)
- [Adds error results to Elements updates](https://docs.stripe.com/changelog/endive/2026-12-16/elements-update-error-handling.md)

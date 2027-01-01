<!-- Source URL: https://docs.stripe.com/payments/payment-methods/custom-payment-methods/redirect -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Redirect-based payment methods

Let customers pay with a payment method that redirects them to your payment method provider.

Add a custom payment method to [Stripe Checkout](https://docs.stripe.com/payments/checkout/how-checkout-works.md) that redirects customers to your payment method provider, such as PayPal. Your provider processes the payment. Redirect-based payment methods require the Checkout Sessions API.

When a customer pays, Stripe calls an adapter that you build and host. The adapter initiates the payment with your provider and returns a URL. Stripe redirects the customer to that URL, and the adapter reports the payment result to Stripe.

### Interested in redirect-based custom payment methods?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/payment-methods/custom-payment-methods/redirect" \
  -d '{"email": "EMAIL", "preview": "checkout_orchestration_preview"}'
```

## See also

- [Custom payment methods](https://docs.stripe.com/payments/payment-methods/custom-payment-methods.md)
- [Payment Records](https://docs.stripe.com/payments/payment-records.md)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-pay-pal-one-time-payment-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizePayPalOneTimePaymentPayload

Object · GraphQL API

Top-level fields returned from a tokenized PayPal account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [tokenizePayPalOneTimePayment](/braintree/graphql/reference/mutations/tokenize-pay-pal-one-time-payment) — Mutation

## GraphQL definition

```graphql
type TokenizePayPalOneTimePaymentPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

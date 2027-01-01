<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-apple-pay-card-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeApplePayCardPayload

Object · GraphQL API

Top-level fields returned from a tokenized Apple Pay card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.
- `type` (`String`): Type of the payment method.

## Used by

- [tokenizeApplePayCard](/braintree/graphql/reference/mutations/tokenize-apple-pay-card) — Mutation

## GraphQL definition

```graphql
type TokenizeApplePayCardPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
  type: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

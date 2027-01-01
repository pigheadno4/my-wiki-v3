<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-samsung-pay-card-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeSamsungPayCardPayload

Object · GraphQL API

Top-level fields returned from a tokenized Samsung Pay card.

Deprecated: Samsung pay is no longer supported.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `singleUseToken` (`PaymentMethod`) — deprecated since 2018-08-07: A one-time-use reference to tokenized sensitive information.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [tokenizeSamsungPayCard](/braintree/graphql/reference/mutations/tokenize-samsung-pay-card) — Mutation

## GraphQL definition

```graphql
type TokenizeSamsungPayCardPayload {
  clientMutationId: String
  singleUseToken: PaymentMethod @deprecated(reason: "Use `paymentMethod` instead.")
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

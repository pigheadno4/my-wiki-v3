<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-magstripe-card-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeMagstripeCardPayload

Object · GraphQL API

Top-level fields returned from a tokenized magstripe card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [tokenizeMagstripeCard](/braintree/graphql/reference/mutations/tokenize-magstripe-card) — Mutation

## GraphQL definition

```graphql
type TokenizeMagstripeCardPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

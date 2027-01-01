<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-samsung-pay-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeSamsungPayCardInput

Input · GraphQL API

Top-level input field for tokenizing a Samsung Pay card.

Deprecated: Samsung pay is no longer supported.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `samsungPayCard` (`SamsungPayCardInput!`) — required: Input fields for a Samsung Pay card.

## Used by

- [tokenizeSamsungPayCard](/braintree/graphql/reference/mutations/tokenize-samsung-pay-card) — Mutation; input

## GraphQL definition

```graphql
input TokenizeSamsungPayCardInput {
  clientMutationId: String
  samsungPayCard: SamsungPayCardInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

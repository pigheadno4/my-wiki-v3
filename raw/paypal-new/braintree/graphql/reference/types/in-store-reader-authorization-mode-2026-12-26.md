<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-authorization-mode.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderAuthorizationMode

Enum · GraphQL API

The authorization mode used to perform the transaction.

## Values

- `CARD`
- `ISSUER`

## Used by

- [CardPresentOriginDetails](/braintree/graphql/reference/types/card-present-origin-details) — Object; authorizationMode
- [EmvCardOriginDetails](/braintree/graphql/reference/types/emv-card-origin-details) — Object; authorizationMode

## GraphQL definition

```graphql
enum InStoreReaderAuthorizationMode {
  CARD
  ISSUER
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

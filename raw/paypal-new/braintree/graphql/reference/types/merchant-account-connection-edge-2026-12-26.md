<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountConnectionEdge

Object · GraphQL API

A merchant account within a MerchantAccountConnection.

## Fields

- `cursor` (`String`): This merchant account's location within the MerchantAccountConnection. Used for requesting additional pages.
- `node` (`MerchantAccount`): The merchant account.

## Used by

- [MerchantAccountConnection](/braintree/graphql/reference/types/merchant-account-connection) — Object; edges

## GraphQL definition

```graphql
type MerchantAccountConnectionEdge {
  cursor: String
  node: MerchantAccount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

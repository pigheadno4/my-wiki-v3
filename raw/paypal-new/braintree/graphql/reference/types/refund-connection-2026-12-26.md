<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundConnection

Object · GraphQL API

A paginated list of refunds.

## Fields

- `edges` (`[RefundConnectionEdge]`): A list of refunds.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of refunds contained in `edges`.

## Used by

- [refunds](/braintree/graphql/reference/queries/refunds) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; refunds

## GraphQL definition

```graphql
type RefundConnection {
  edges: [RefundConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

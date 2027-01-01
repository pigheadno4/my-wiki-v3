<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeConnection

Object · GraphQL API

A paginated list of disputes.

## Fields

- `edges` (`[DisputeConnectionEdge]`): A list of disputes.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of disputes contained in `edges`.

## Used by

- [disputes](/braintree/graphql/reference/queries/disputes) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; disputes

## GraphQL definition

```graphql
type DisputeConnection {
  edges: [DisputeConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

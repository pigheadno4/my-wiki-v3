<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/customer-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomerConnection

Object · GraphQL API

A paginated list of customers.

## Fields

- `edges` (`[CustomerConnectionEdge]`): A list of customers.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of customers contained in `edges`.

## Used by

- [customers](/braintree/graphql/reference/queries/customers) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; customers

## GraphQL definition

```graphql
type CustomerConnection {
  edges: [CustomerConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

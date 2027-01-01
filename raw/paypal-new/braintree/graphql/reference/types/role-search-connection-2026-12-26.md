<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/role-search-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RoleSearchConnection

Object · GraphQL API

A paginated list of searched merchant roles.

## Fields

- `edges` (`[RoleConnectionEdge]`): A list of merchant roles.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of roles contained in `edges`.

## Used by

- [roles](/braintree/graphql/reference/queries/roles) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; roles

## GraphQL definition

```graphql
type RoleSearchConnection {
  edges: [RoleConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

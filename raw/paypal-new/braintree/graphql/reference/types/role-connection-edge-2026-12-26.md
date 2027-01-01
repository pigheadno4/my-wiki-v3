<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/role-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RoleConnectionEdge

Object · GraphQL API

An role within an RoleSearchConnection.

## Fields

- `cursor` (`String`): The role within the RoleSearchConnection. Used for requesting additional pages.
- `node` (`Role`): The role.

## Used by

- [RoleSearchConnection](/braintree/graphql/reference/types/role-search-connection) — Object; edges

## GraphQL definition

```graphql
type RoleConnectionEdge {
  cursor: String
  node: Role
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

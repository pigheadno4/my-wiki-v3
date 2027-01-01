<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/role-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RoleSearchInput

Input · GraphQL API

Input fields for searching for merchant roles.

## Fields

- `id` (`SearchValueInput`): Find merchant roles with an ID or IDs.

## Used by

- [roles](/braintree/graphql/reference/queries/roles) — Query; input
- [Search](/braintree/graphql/reference/types/search) — Object; roles(input)

## GraphQL definition

```graphql
input RoleSearchInput {
  id: SearchValueInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

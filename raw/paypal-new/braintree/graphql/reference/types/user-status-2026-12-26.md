<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/user-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UserStatus

Enum · GraphQL API

The status of the user.

## Values

- `ACTIVE`
- `DELETED`
- `PASSIVE`
- `PENDING`
- `SUSPENDED`

## Used by

- [User](/braintree/graphql/reference/types/user) — Object; status
- [Viewer](/braintree/graphql/reference/types/viewer) — Object; status

## GraphQL definition

```graphql
enum UserStatus {
  ACTIVE
  DELETED
  PASSIVE
  PENDING
  SUSPENDED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

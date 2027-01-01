<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountType

Enum · GraphQL API

The type of US Bank Account.

## Values

- `CHECKING`
- `SAVINGS`

## Used by

- [UsBankAccountDetails](/braintree/graphql/reference/types/us-bank-account-details) — Object; accountType
- [UsBankAccountInput](/braintree/graphql/reference/types/us-bank-account-input) — Input; accountType
- [UsBankLoginInput](/braintree/graphql/reference/types/us-bank-login-input) — Input; accountType

## GraphQL definition

```graphql
enum UsBankAccountType {
  CHECKING
  SAVINGS
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

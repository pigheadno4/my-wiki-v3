<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/account-creation-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AccountCreationStatus

Enum · GraphQL API

The status of the business account creation request.

## Values

- `COMPLETED`
- `DECLINED`
- `IN_SETUP`
- `IN_VETTING`
- `SUBMITTED`

## Used by

- [AccountCreationStatusSearchInput](/braintree/graphql/reference/types/account-creation-status-search-input) — Input; in, is
- [BusinessAccountCreationRequest](/braintree/graphql/reference/types/business-account-creation-request) — Object; creationStatus

## GraphQL definition

```graphql
enum AccountCreationStatus {
  COMPLETED
  DECLINED
  IN_SETUP
  IN_VETTING
  SUBMITTED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

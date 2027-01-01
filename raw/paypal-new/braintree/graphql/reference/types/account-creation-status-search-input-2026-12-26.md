<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/account-creation-status-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AccountCreationStatusSearchInput

Input · GraphQL API

Input fields for searching for BusinessAccountCreationRequests by their `AccountCreationStatus`.

## Fields

- `is` (`AccountCreationStatus`): The creation status is exactly this value.
- `in` (`[AccountCreationStatus!]`): The creation status is one of these values.

## Used by

- [BusinessAccountCreationRequestSearchInput](/braintree/graphql/reference/types/business-account-creation-request-search-input) — Input; status

## GraphQL definition

```graphql
input AccountCreationStatusSearchInput {
  is: AccountCreationStatus
  in: [AccountCreationStatus!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

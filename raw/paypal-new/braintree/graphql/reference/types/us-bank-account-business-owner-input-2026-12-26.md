<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-business-owner-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountBusinessOwnerInput

Input · GraphQL API

The name of the owner of a business US bank account.

## Fields

- `businessName` (`String!`) — required: The name of the business that owns the account.

## Used by

- [UsBankAccountInput](/braintree/graphql/reference/types/us-bank-account-input) — Input; businessOwner
- [UsBankLoginInput](/braintree/graphql/reference/types/us-bank-login-input) — Input; businessOwner

## GraphQL definition

```graphql
input UsBankAccountBusinessOwnerInput {
  businessName: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

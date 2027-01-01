<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-individual-owner-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountIndividualOwnerInput

Input · GraphQL API

The name of the owner of a personal US bank account.

## Fields

- `firstName` (`String!`) — required: The first name of the accountholder.
- `lastName` (`String!`) — required: The last name of the accountholder.

## Used by

- [UsBankAccountInput](/braintree/graphql/reference/types/us-bank-account-input) — Input; individualOwner
- [UsBankLoginInput](/braintree/graphql/reference/types/us-bank-login-input) — Input; individualOwner

## GraphQL definition

```graphql
input UsBankAccountIndividualOwnerInput {
  firstName: String!
  lastName: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

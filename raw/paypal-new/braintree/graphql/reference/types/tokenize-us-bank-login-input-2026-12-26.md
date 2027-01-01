<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-us-bank-login-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeUsBankLoginInput

Input · GraphQL API

Top-level input fields for tokenizing a US bank login.

Deprecated: US bank logins are no longer supported.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `usBankLogin` (`UsBankLoginInput!`) — required: Input fields for a US bank login.

## Used by

- [tokenizeUsBankLogin](/braintree/graphql/reference/mutations/tokenize-us-bank-login) — Mutation; input

## GraphQL definition

```graphql
input TokenizeUsBankLoginInput {
  clientMutationId: String
  usBankLogin: UsBankLoginInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

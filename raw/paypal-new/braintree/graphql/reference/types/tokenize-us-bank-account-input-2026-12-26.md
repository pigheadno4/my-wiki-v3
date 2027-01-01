<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-us-bank-account-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeUsBankAccountInput

Input · GraphQL API

Top-level input fields for tokenizing a US bank account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `usBankAccount` (`UsBankAccountInput!`) — required: Input fields for a US bank account object.

## Used by

- [tokenizeUsBankAccount](/braintree/graphql/reference/mutations/tokenize-us-bank-account) — Mutation; input

## GraphQL definition

```graphql
input TokenizeUsBankAccountInput {
  clientMutationId: String
  usBankAccount: UsBankAccountInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

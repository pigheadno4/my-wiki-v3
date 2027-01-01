<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-client-token-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateClientTokenInput

Input · GraphQL API

Top-level input field for generating a client token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `clientToken` (`ClientTokenInput`): Input fields for creating a client token.

## Used by

- [createClientToken](/braintree/graphql/reference/mutations/create-client-token) — Mutation; input

## GraphQL definition

```graphql
input CreateClientTokenInput {
  clientMutationId: String
  clientToken: ClientTokenInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

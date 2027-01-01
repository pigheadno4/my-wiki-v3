<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-network-token-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeNetworkTokenInput

Input · GraphQL API

Top-level input field for tokenizing a network token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `networkToken` (`NetworkTokenInput!`) — required: Input fields for a network token object.

## Used by

- [tokenizeNetworkToken](/braintree/graphql/reference/mutations/tokenize-network-token) — Mutation; input

## GraphQL definition

```graphql
input TokenizeNetworkTokenInput {
  clientMutationId: String
  networkToken: NetworkTokenInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

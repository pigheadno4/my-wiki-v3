<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-universal-access-token-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateUniversalAccessTokenInput

Input · GraphQL API

Top-level input field for generating a PayPal access token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customerId` (`ID`): The ID of an existing customer. Including this will allow the access token to interact with this customer's data.
- `type` (`ACRType!`) — required: Authentication context class reference for the universal access token.

## Used by

- [createUniversalAccessToken](/braintree/graphql/reference/mutations/create-universal-access-token) — Mutation; input

## GraphQL definition

```graphql
input CreateUniversalAccessTokenInput {
  clientMutationId: String
  customerId: ID
  type: ACRType!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

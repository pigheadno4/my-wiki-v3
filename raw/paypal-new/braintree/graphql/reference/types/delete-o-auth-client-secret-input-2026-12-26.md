<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-o-auth-client-secret-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteOAuthClientSecretInput

Input · GraphQL API

Input fields for deleting an OAuth client secret.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `secret` (`String!`) — required: The secret value to be deleted.

## Used by

- [deleteOAuthClientSecret](/braintree/graphql/reference/mutations/delete-oauth-client-secret) — Mutation; input

## GraphQL definition

```graphql
input DeleteOAuthClientSecretInput {
  clientMutationId: String
  secret: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

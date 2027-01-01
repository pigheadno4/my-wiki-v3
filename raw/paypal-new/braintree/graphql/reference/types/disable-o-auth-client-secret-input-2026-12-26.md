<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/disable-o-auth-client-secret-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisableOAuthClientSecretInput

Input · GraphQL API

Input fields for disabling an OAuth client secret.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `secret` (`String!`) — required: The secret value to be disabled.

## Used by

- [disableOAuthClientSecret](/braintree/graphql/reference/mutations/disable-oauth-client-secret) — Mutation; input

## GraphQL definition

```graphql
input DisableOAuthClientSecretInput {
  clientMutationId: String
  secret: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

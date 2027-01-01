<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-o-auth-client-secret-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateOAuthClientSecretInput

Input · GraphQL API

Input fields for creating a new OAuth client secret.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [createOAuthClientSecret](/braintree/graphql/reference/mutations/create-oauth-client-secret) — Mutation; input

## GraphQL definition

```graphql
input CreateOAuthClientSecretInput {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

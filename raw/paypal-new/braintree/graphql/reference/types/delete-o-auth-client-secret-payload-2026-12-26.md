<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-o-auth-client-secret-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteOAuthClientSecretPayload

Object · GraphQL API

Details about OAuth client secret delete operation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteOAuthClientSecret](/braintree/graphql/reference/mutations/delete-oauth-client-secret) — Mutation

## GraphQL definition

```graphql
type DeleteOAuthClientSecretPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

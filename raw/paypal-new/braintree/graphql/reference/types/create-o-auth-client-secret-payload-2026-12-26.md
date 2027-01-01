<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-o-auth-client-secret-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateOAuthClientSecretPayload

Object · GraphQL API

Details about OAuth client secret created for merchant.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `secret` (`String`): The client secret value.

## Used by

- [createOAuthClientSecret](/braintree/graphql/reference/mutations/create-oauth-client-secret) — Mutation

## GraphQL definition

```graphql
type CreateOAuthClientSecretPayload {
  clientMutationId: String
  secret: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

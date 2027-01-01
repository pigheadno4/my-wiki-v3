<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/disable-o-auth-client-secret-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisableOAuthClientSecretPayload

Object · GraphQL API

Details about OAuth client secret disable operation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `oauthClientSecret` (`OAuthClientSecret`): OAuth Client Secret details.

## Used by

- [disableOAuthClientSecret](/braintree/graphql/reference/mutations/disable-oauth-client-secret) — Mutation

## GraphQL definition

```graphql
type DisableOAuthClientSecretPayload {
  clientMutationId: String
  oauthClientSecret: OAuthClientSecret
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

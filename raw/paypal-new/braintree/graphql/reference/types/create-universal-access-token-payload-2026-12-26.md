<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-universal-access-token-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateUniversalAccessTokenPayload

Object · GraphQL API

Top-level fields returned when creating a universal access token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `accessToken` (`AccessToken`): The created universal access token.

## Used by

- [createUniversalAccessToken](/braintree/graphql/reference/mutations/create-universal-access-token) — Mutation

## GraphQL definition

```graphql
type CreateUniversalAccessTokenPayload {
  clientMutationId: String
  accessToken: AccessToken
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

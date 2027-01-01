<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/access-token.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AccessToken

Object · GraphQL API

An OAuth access token.

## Fields

- `accessToken` (`String`): The access token.
- `refreshToken` (`String`): The refresh token for getting a new access token.
- `tokenType` (`OAuthTokenType`): The type of token.
- `expiresAt` (`String`): Expiration in ISO time format.

## Used by

- [CreateUniversalAccessTokenPayload](/braintree/graphql/reference/types/create-universal-access-token-payload) — Object; accessToken

## GraphQL definition

```graphql
type AccessToken {
  accessToken: String
  refreshToken: String
  tokenType: OAuthTokenType
  expiresAt: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/o-auth-client-secret.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# OAuthClientSecret

Object · GraphQL API

OAuth Client Secret details.

## Fields

- `maskedSecret` (`String`): Masked client secret value.
- `disabled` (`Boolean`): True if secret is disabled.

## Used by

- [DisableOAuthClientSecretPayload](/braintree/graphql/reference/types/disable-o-auth-client-secret-payload) — Object; oauthClientSecret

## GraphQL definition

```graphql
type OAuthClientSecret {
  maskedSecret: String
  disabled: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

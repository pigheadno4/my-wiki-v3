<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/disable-oauth-client-secret.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# disableOAuthClientSecret

Mutation · GraphQL API

Disable an OAuth client secret.
To call this mutation you must obtain an OAuth Access Token with scope MANAGE_OAUTH_CLIENT_SECRETS,
the associated merchant must have [IP or hostname restrictions](https://developer.paypal.com/braintree/articles/risk-and-security/allowlisting) enabled and you must send your request from a host
that is allowed by the merchant's allowed hosts list.

## Authentication

- SERVER

## Input

- `input` (`DisableOAuthClientSecretInput!`) — required

## Returns [DisableOAuthClientSecretPayload](/braintree/graphql/reference/types/disable-o-auth-client-secret-payload)

Details about OAuth client secret disable operation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `oauthClientSecret` (`OAuthClientSecret`): OAuth Client Secret details.

## Examples

### Disable OAuth client secret

Input fields for disabling an OAuth client secret.

```graphql
mutation disableOAuthClientSecret($input: DisableOAuthClientSecretInput!) {
  disableOAuthClientSecret(input: $input) {
    clientMutationId
    oauthClientSecret {
      maskedSecret
      disabled
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

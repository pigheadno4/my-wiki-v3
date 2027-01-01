<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/o-auth-application.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# OAuthApplication

Object · GraphQL API

Information about an OAuth Application.

## Fields

- `clientId` (`String`): The unique identifier of the OAuth application.
- `name` (`String`): The name of the OAuth application.

## Used by

- [FacilitatorDetails](/braintree/graphql/reference/types/facilitator-details) — Object; oauthApplication

## GraphQL definition

```graphql
type OAuthApplication {
  clientId: String
  name: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

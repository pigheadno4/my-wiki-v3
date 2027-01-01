<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/customer-authentication-indicator.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomerAuthenticationIndicator

Enum · GraphQL API

A value indicating when to perform further customer authentication.

## Values

- `OPTIONAL`: Indicates further authentication is optional.
- `REQUIRED`: Indicates further authentication should be performed.
- `UNAVAILABLE`: Customer authentication indicator information is unavailable at this time.

## Used by

- [AuthenticationInsight](/braintree/graphql/reference/types/authentication-insight) — Object; customerAuthenticationIndicator

## GraphQL definition

```graphql
enum CustomerAuthenticationIndicator {
  OPTIONAL
  REQUIRED
  UNAVAILABLE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

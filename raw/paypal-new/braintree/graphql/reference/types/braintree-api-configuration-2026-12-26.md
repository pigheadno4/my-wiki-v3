<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/braintree-api-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BraintreeApiConfiguration

Object · GraphQL API

Configuration for payment methods in legacy clients.

## Fields

- `url` (`String`): The URL for tokenizing payment methods.
- `accessToken` (`String`): The authentication for tokenizing payment methods.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; braintreeApi

## GraphQL definition

```graphql
type BraintreeApiConfiguration {
  url: String
  accessToken: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

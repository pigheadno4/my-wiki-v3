<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/kount-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# KountConfiguration

Object · GraphQL API

Configuration for Kount fraud tools.

## Fields

- `merchantId` (`String`): The Kount merchant ID used to identify the fraud data collection request.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; kount

## GraphQL definition

```graphql
type KountConfiguration {
  merchantId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

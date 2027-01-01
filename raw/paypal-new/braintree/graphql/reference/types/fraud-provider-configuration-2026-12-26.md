<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/fraud-provider-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FraudProviderConfiguration

Object · GraphQL API

Configuration for fraud protection provider.

## Fields

- `merchantId` (`String`): The merchant ID used by the fraud protection provider to identify the fraud data collection request.
- `name` (`String`): The name of the fraud provider.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; fraudProvider

## GraphQL definition

```graphql
type FraudProviderConfiguration {
  merchantId: String
  name: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

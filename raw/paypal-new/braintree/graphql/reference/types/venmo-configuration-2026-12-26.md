<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoConfiguration

Object · GraphQL API

Configuration for Pay with Venmo.

## Fields

- `merchantId` (`String`): The Venmo merchant ID.
- `accessToken` (`String`): Authorization to use when tokenizing a Venmo payment method.
- `environment` (`VenmoEnvironment`): The Venmo environment.
- `enrichedCustomerDataEnabled` (`Boolean`): Indicates whether Enriched Customer Data is enabled for your merchant.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; venmo

## GraphQL definition

```graphql
type VenmoConfiguration {
  merchantId: String
  accessToken: String
  environment: VenmoEnvironment
  enrichedCustomerDataEnabled: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

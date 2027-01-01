<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/i-deal-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IDealConfiguration

Object · GraphQL API

Configuration for iDEAL.

## Fields

- `routeId` (`String`): The route ID used to process an iDEAL payment.
- `assetsUrl` (`String`): A URL used to redirect the customer to the bank's web page.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; ideal

## GraphQL definition

```graphql
type IDealConfiguration {
  routeId: String
  assetsUrl: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-authentication-delivery-timeframe.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureAuthenticationDeliveryTimeframe

Enum · GraphQL API

Indicates the delivery timeframe if applicable.

## Values

- `ELECTRONIC_DELIVERY`
- `OVERNIGHT_SHIPPING`
- `SAME_DAY_SHIPPING`
- `TWO_OR_MORE_DAY_SHIPPING`

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; deliveryTimeframe

## GraphQL definition

```graphql
enum ThreeDSecureAuthenticationDeliveryTimeframe {
  ELECTRONIC_DELIVERY
  OVERNIGHT_SHIPPING
  SAME_DAY_SHIPPING
  TWO_OR_MORE_DAY_SHIPPING
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

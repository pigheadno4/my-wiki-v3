<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-three-d-secure-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountThreeDSecureConfiguration

Object · GraphQL API

Details about the 3D Secure configuration of the merchant account.

## Fields

- `v1` (`MerchantAccountThreeDSecureVersionConfiguration`): Configuration for 3D Secure v1.
- `v2` (`MerchantAccountThreeDSecureVersionConfiguration`): Configuration for 3D Secure v2.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; threeDSecure

## GraphQL definition

```graphql
type MerchantAccountThreeDSecureConfiguration {
  v1: MerchantAccountThreeDSecureVersionConfiguration
  v2: MerchantAccountThreeDSecureVersionConfiguration
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

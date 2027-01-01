<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-three-d-secure-version-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountThreeDSecureVersionConfiguration

Object · GraphQL API

Details about the configuration of a version of 3D Secure for the merchant account.

## Fields

- `supportedCardBrands` (`[CreditCardBrandCode!]`): Card types enabled for this 3D Secure version.

## Used by

- [MerchantAccountThreeDSecureConfiguration](/braintree/graphql/reference/types/merchant-account-three-d-secure-configuration) — Object; v1, v2

## GraphQL definition

```graphql
type MerchantAccountThreeDSecureVersionConfiguration {
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

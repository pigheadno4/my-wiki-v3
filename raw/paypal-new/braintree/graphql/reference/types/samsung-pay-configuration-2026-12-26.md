<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/samsung-pay-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SamsungPayConfiguration

Object · GraphQL API

Configuration for Samsung Pay on Android.

Deprecated: Samsung Pay is no longer supported.

## Fields

- `displayName` (`String`): A string used to identify the merchant to the customer.
- `environment` (`SamsungPayEnvironment`): The Samsung Pay environment.
- `serviceId` (`String`): The Samsung Pay service ID.
- `samsungAuthorization` (`String`): Authorization to use when tokenizing Samsung Pay.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Samsung Pay.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; samsungPay

## GraphQL definition

```graphql
type SamsungPayConfiguration {
  displayName: String
  environment: SamsungPayEnvironment
  serviceId: String
  samsungAuthorization: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

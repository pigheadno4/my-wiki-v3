<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/masterpass-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MasterpassConfiguration

Object · GraphQL API

Configuration for Masterpass.

## Fields

- `merchantCheckoutId` (`String`): The Masterpass merchant checkout ID used to identify the merchant in Masterpass requests.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Masterpass.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; masterpass

## GraphQL definition

```graphql
type MasterpassConfiguration {
  merchantCheckoutId: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

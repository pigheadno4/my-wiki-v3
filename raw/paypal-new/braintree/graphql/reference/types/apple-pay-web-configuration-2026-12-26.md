<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/apple-pay-web-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ApplePayWebConfiguration

Object · GraphQL API

Configuration for Apple Pay on web.

## Fields

- `countryCode` (`CountryCodeAlpha2`): The merchant's Apple Pay country code.
- `currencyCode` (`CurrencyCodeAlpha`): The merchant's Apple Pay currency code.
- `merchantIdentifier` (`String`): The merchant identifier that must be supplied when making an Apple Pay request.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Apple Pay.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; applePayWeb

## GraphQL definition

```graphql
type ApplePayWebConfiguration {
  countryCode: CountryCodeAlpha2
  currencyCode: CurrencyCodeAlpha
  merchantIdentifier: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

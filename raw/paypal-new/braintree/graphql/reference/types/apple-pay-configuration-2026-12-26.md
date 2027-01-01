<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/apple-pay-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ApplePayConfiguration

Object · GraphQL API

Configuration for Apple Pay on iOS.

## Fields

- `status` (`ApplePayStatus`): The environment being used for Apple Pay.
- `countryCode` (`CountryCodeAlpha2`): The country code of the acquiring bank where the transaction is likely to be processed.
- `currencyCode` (`CurrencyCodeAlpha`): The merchant's Apple Pay currency code.
- `merchantIdentifier` (`String`): The merchant identifier that must be supplied when making an Apple Pay request.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Apple Pay.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; applePay

## GraphQL definition

```graphql
type ApplePayConfiguration {
  status: ApplePayStatus
  countryCode: CountryCodeAlpha2
  currencyCode: CurrencyCodeAlpha
  merchantIdentifier: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

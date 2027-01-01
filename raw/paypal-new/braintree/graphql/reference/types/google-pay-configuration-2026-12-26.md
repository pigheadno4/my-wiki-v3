<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/google-pay-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GooglePayConfiguration

Object · GraphQL API

Configuration for Google Pay on Android and the web.

## Fields

- `countryCode` (`CountryCodeAlpha2`): The country code of the acquiring bank where the transaction is likely to be processed.
- `displayName` (`String`): A string used to identify the merchant to the customer.
- `environment` (`GooglePayEnvironment`): The environment being used for Google Pay.
- `googleAuthorization` (`String`) — deprecated since 2018-02-26: Authorization to use when tokenizing a Google Pay payment method.
- `paypalClientId` (`String`): A string used to identify the merchant's PayPal account when generating a PayPal Closed Loop Token.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Google Pay.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; googlePay

## GraphQL definition

```graphql
type GooglePayConfiguration {
  countryCode: CountryCodeAlpha2
  displayName: String
  environment: GooglePayEnvironment
  googleAuthorization: String @deprecated(reason: "This field is included for supporting legacy clients.")
  paypalClientId: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

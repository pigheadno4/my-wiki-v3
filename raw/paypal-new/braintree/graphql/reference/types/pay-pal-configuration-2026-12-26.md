<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalConfiguration

Object · GraphQL API

Configuration for PayPal.

## Fields

- `displayName` (`String`): The merchant's company name for displaying to customers in the PayPal UI.
- `clientId` (`String`): The merchant's PayPal client ID.
- `privacyUrl` (`String`) — deprecated since 2023-08-09: The merchant's privacy policy URL.
- `userAgreementUrl` (`String`) — deprecated since 2023-08-09: The merchant's user agreement URL.
- `assetsUrl` (`String`): A URL pointing to the base path of Braintree's web pages used for various browser switches and popups.
- `environment` (`PayPalEnvironment`): The PayPal environment.
- `environmentNoNetwork` (`Boolean`) — deprecated since 2018-07-12: For internal use only.
- `unvettedMerchant` (`Boolean`): Whether or not the merchant has been vetted.
- `braintreeClientId` (`String`): Braintree's PayPal client ID.
- `billingAgreementsEnabled` (`Boolean`): Whether billing agreements are enabled and should be used instead of future payments.
- `merchantAccountId` (`String`): The merchant account being used. This affects the currency code and other options.
- `currencyCode` (`CurrencyCodeAlpha`): The currency code to use.
- `payeeEmail` (`String`): The email address of the PayPal account that will receive the funds when a transaction is created.
- `directBaseUrl` (`String`) — deprecated since 2018-02-12: For internal use only.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; paypal

## GraphQL definition

```graphql
type PayPalConfiguration {
  displayName: String
  clientId: String
  privacyUrl: String @deprecated(reason: "This field is deprecated and will no longer be returned")
  userAgreementUrl: String @deprecated(reason: "This field is deprecated and will no longer be returned")
  assetsUrl: String
  environment: PayPalEnvironment
  environmentNoNetwork: Boolean @deprecated(reason: "This field is only included for internal testing purposes.")
  unvettedMerchant: Boolean
  braintreeClientId: String
  billingAgreementsEnabled: Boolean
  merchantAccountId: String
  currencyCode: CurrencyCodeAlpha
  payeeEmail: String
  directBaseUrl: String @deprecated(reason: "This field is only included for internal testing purposes.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

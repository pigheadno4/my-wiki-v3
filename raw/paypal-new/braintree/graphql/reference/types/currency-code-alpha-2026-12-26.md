<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/currency-code-alpha.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CurrencyCodeAlpha

Scalar · GraphQL API

An [ISO 4217 alpha](https://en.wikipedia.org/wiki/ISO_4217) currency code. Braintree only accepts [specific alpha values](https://developers.braintreepayments.com/reference/general/currencies).

## Used by

- [ApplePayConfiguration](/braintree/graphql/reference/types/apple-pay-configuration) — Object; currencyCode
- [ApplePayWebConfiguration](/braintree/graphql/reference/types/apple-pay-web-configuration) — Object; currencyCode
- [ExchangeRateQuoteInput](/braintree/graphql/reference/types/exchange-rate-quote-input) — Input; baseCurrency, quoteCurrency
- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; currencyCode
- [MonetaryAmount](/braintree/graphql/reference/types/monetary-amount) — Object; currencyCode, currencyIsoCode
- [MonetaryAmountInput](/braintree/graphql/reference/types/monetary-amount-input) — Input; currencyCode
- [PayPalConfiguration](/braintree/graphql/reference/types/pay-pal-configuration) — Object; currencyCode
- [PayPalRecurringBillingPlanMetadataInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-plan-metadata-input) — Input; currencyCode
- [RecurringBillingSubscriptionStatusEvent](/braintree/graphql/reference/types/recurring-billing-subscription-status-event) — Object; currencyIsoCode
- [SelectedPayPalFinancingOptionInput](/braintree/graphql/reference/types/selected-pay-pal-financing-option-input) — Input; currencyCode
- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; giftCardCurrencyCode

## GraphQL definition

```graphql
scalar CurrencyCodeAlpha
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

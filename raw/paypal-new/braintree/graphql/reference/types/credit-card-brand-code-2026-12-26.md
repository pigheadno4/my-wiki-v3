<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/credit-card-brand-code.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreditCardBrandCode

Enum · GraphQL API

A code identifying the card brand.

## Values

- `AMERICAN_EXPRESS`
- `CITI`
- `DINERS`
- `DISCOVER`
- `ELO`
- `HIPER`
- `HIPERCARD`
- `INTERNATIONAL_MAESTRO`
- `JCB`
- `MASTERCARD`
- `NARANJA`
- `SOLO`
- `SWITCH`
- `TROY`
- `UK_MAESTRO`
- `UNION_PAY`
- `UNKNOWN`
- `VERVE`
- `VISA`

## Used by

- [ApplePayConfiguration](/braintree/graphql/reference/types/apple-pay-configuration) — Object; supportedCardBrands
- [ApplePayWebConfiguration](/braintree/graphql/reference/types/apple-pay-web-configuration) — Object; supportedCardBrands
- [CreditCardConfiguration](/braintree/graphql/reference/types/credit-card-configuration) — Object; supportedCardBrands
- [CreditCardDetails](/braintree/graphql/reference/types/credit-card-details) — Object; brandCode
- [GooglePayConfiguration](/braintree/graphql/reference/types/google-pay-configuration) — Object; supportedCardBrands
- [MasterpassConfiguration](/braintree/graphql/reference/types/masterpass-configuration) — Object; supportedCardBrands
- [MerchantAccountThreeDSecureVersionConfiguration](/braintree/graphql/reference/types/merchant-account-three-d-secure-version-configuration) — Object; supportedCardBrands
- [NetworkTokenOriginDetailsInput](/braintree/graphql/reference/types/network-token-origin-details-input) — Input; sourceCardType
- [SamsungPayCardDetails](/braintree/graphql/reference/types/samsung-pay-card-details) — Object; brandCode
- [SamsungPayConfiguration](/braintree/graphql/reference/types/samsung-pay-configuration) — Object; supportedCardBrands
- [SearchCreditCardBrandCodeInput](/braintree/graphql/reference/types/search-credit-card-brand-code-input) — Input; in, is
- [VisaCheckoutConfiguration](/braintree/graphql/reference/types/visa-checkout-configuration) — Object; supportedCardBrands

## GraphQL definition

```graphql
enum CreditCardBrandCode {
  AMERICAN_EXPRESS
  CITI
  DINERS
  DISCOVER
  ELO
  HIPER
  HIPERCARD
  INTERNATIONAL_MAESTRO
  JCB
  MASTERCARD
  NARANJA
  SOLO
  SWITCH
  TROY
  UK_MAESTRO
  UNION_PAY
  UNKNOWN
  VERVE
  VISA
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

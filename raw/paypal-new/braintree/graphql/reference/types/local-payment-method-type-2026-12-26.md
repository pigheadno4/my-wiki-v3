<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/local-payment-method-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LocalPaymentMethodType

Enum · GraphQL API

A value identifying the type of regional payment method.

## Values

- `ALIPAY`
- `BANCOMATPAY`
- `BANCONTACT`
- `BIZUM`
- `BLIK`
- `BLIK_PAY_LATER`
- `BOLETOBANCARIO` — deprecated since 2024-12-12
- `CRYPTO`
- `EPS`
- `GIROPAY`
- `GRABPAY`
- `IDEAL`
- `KLARNA`
- `MBWAY`
- `MULTIBANCO`
- `MYBANK`
- `OXXO`
- `OXXO_PAY`
- `P24`
- `PAYU`
- `PAY_UPON_INVOICE`
- `PIX_INTERNATIONAL`
- `SATISPAY`
- `SEPA`
- `SKRILL`
- `SOFORT`
- `SWISH`
- `TRUSTLY`
- `TWINT`
- `VERKKOPANKKI`
- `VIPPS`
- `WECHAT_PAY`

## Used by

- [LocalPaymentContext](/braintree/graphql/reference/types/local-payment-context) — Object; type
- [LocalPaymentContextInput](/braintree/graphql/reference/types/local-payment-context-input) — Input; type
- [LocalPaymentDetails](/braintree/graphql/reference/types/local-payment-details) — Object; type

## GraphQL definition

```graphql
enum LocalPaymentMethodType {
  ALIPAY
  BANCOMATPAY
  BANCONTACT
  BIZUM
  BLIK
  BLIK_PAY_LATER
  BOLETOBANCARIO @deprecated(reason: "Boleto Bancário is no longer supported.")
  CRYPTO
  EPS
  GIROPAY
  GRABPAY
  IDEAL
  KLARNA
  MBWAY
  MULTIBANCO
  MYBANK
  OXXO
  OXXO_PAY
  P24
  PAYU
  PAY_UPON_INVOICE
  PIX_INTERNATIONAL
  SATISPAY
  SEPA
  SKRILL
  SOFORT
  SWISH
  TRUSTLY
  TWINT
  VERKKOPANKKI
  VIPPS
  WECHAT_PAY
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

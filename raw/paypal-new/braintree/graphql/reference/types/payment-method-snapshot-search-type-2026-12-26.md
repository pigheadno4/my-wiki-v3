<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-snapshot-search-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodSnapshotSearchType

Enum · GraphQL API

A value identifying the type of payment method used for a transaction. For certain payment methods such as credit cards, this value also encodes the origin from which a customer provided that payment method.

## Values

- `ALIPAY_VIA_PAYPAL`
- `BANCOMATPAY_VIA_PAYPAL`
- `BANCONTACT_VIA_PAYPAL`
- `BIZUM_VIA_PAYPAL`
- `BLIK_PAY_LATER_VIA_PAYPAL`
- `BLIK_VIA_PAYPAL`
- `BOLETOBANCARIO_VIA_PAYPAL` — deprecated since 2024-12-12
- `CREDIT_CARD`
- `CREDIT_CARD_VIA_APPLE_PAY`
- `CREDIT_CARD_VIA_GOOGLE_PAY`
- `CREDIT_CARD_VIA_MASTERPASS`
- `CREDIT_CARD_VIA_META_CHECKOUT`
- `CREDIT_CARD_VIA_NETWORK_TOKEN`
- `CREDIT_CARD_VIA_SAMSUNG_PAY` — deprecated since 2024-10-30
- `CREDIT_CARD_VIA_VISA_CHECKOUT` — deprecated since 2026-02-03
- `CRYPTO_VIA_PAYPAL`
- `EPS_VIA_PAYPAL`
- `GIROPAY_VIA_PAYPAL`
- `GRABPAY_VIA_PAYPAL`
- `IDEAL_VIA_PAYPAL`
- `KLARNA_VIA_PAYPAL`
- `LOCAL_PAYMENT`
- `MBWAY_VIA_PAYPAL`
- `MULTIBANCO_VIA_PAYPAL`
- `MYBANK_VIA_PAYPAL`
- `OXXO_PAY_VIA_PAYPAL`
- `OXXO_VIA_PAYPAL`
- `P24_VIA_PAYPAL`
- `PAYPAL`
- `PAYU_VIA_PAYPAL`
- `PAY_UPON_INVOICE_VIA_PAYPAL`
- `PIX_INTERNATIONAL_VIA_PAYPAL`
- `SATISPAY_VIA_PAYPAL`
- `SEPA_DIRECT_DEBIT`
- `SEPA_VIA_PAYPAL`
- `SKRILL_VIA_PAYPAL`
- `SOFORT_VIA_PAYPAL`
- `SWISH_VIA_PAYPAL`
- `TRUSTLY_VIA_PAYPAL`
- `TWINT_VIA_PAYPAL`
- `US_BANK_ACCOUNT`
- `VENMO_ACCOUNT`
- `VERKKOPANKKI_VIA_PAYPAL`
- `VIPPS_VIA_PAYPAL`
- `WECHAT_PAY_VIA_PAYPAL`

## Used by

- [SearchPaymentMethodSnapshotTypeInput](/braintree/graphql/reference/types/search-payment-method-snapshot-type-input) — Input; in, is

## GraphQL definition

```graphql
enum PaymentMethodSnapshotSearchType {
  ALIPAY_VIA_PAYPAL
  BANCOMATPAY_VIA_PAYPAL
  BANCONTACT_VIA_PAYPAL
  BIZUM_VIA_PAYPAL
  BLIK_PAY_LATER_VIA_PAYPAL
  BLIK_VIA_PAYPAL
  BOLETOBANCARIO_VIA_PAYPAL @deprecated(reason: "Boleto Bancário is no longer supported.")
  CREDIT_CARD
  CREDIT_CARD_VIA_APPLE_PAY
  CREDIT_CARD_VIA_GOOGLE_PAY
  CREDIT_CARD_VIA_MASTERPASS
  CREDIT_CARD_VIA_META_CHECKOUT
  CREDIT_CARD_VIA_NETWORK_TOKEN
  CREDIT_CARD_VIA_SAMSUNG_PAY @deprecated(reason: "Samsung is no longer supported.")
  CREDIT_CARD_VIA_VISA_CHECKOUT @deprecated(reason: "Visa Checkout is no longer supported.")
  CRYPTO_VIA_PAYPAL
  EPS_VIA_PAYPAL
  GIROPAY_VIA_PAYPAL
  GRABPAY_VIA_PAYPAL
  IDEAL_VIA_PAYPAL
  KLARNA_VIA_PAYPAL
  LOCAL_PAYMENT
  MBWAY_VIA_PAYPAL
  MULTIBANCO_VIA_PAYPAL
  MYBANK_VIA_PAYPAL
  OXXO_PAY_VIA_PAYPAL
  OXXO_VIA_PAYPAL
  P24_VIA_PAYPAL
  PAYPAL
  PAYU_VIA_PAYPAL
  PAY_UPON_INVOICE_VIA_PAYPAL
  PIX_INTERNATIONAL_VIA_PAYPAL
  SATISPAY_VIA_PAYPAL
  SEPA_DIRECT_DEBIT
  SEPA_VIA_PAYPAL
  SKRILL_VIA_PAYPAL
  SOFORT_VIA_PAYPAL
  SWISH_VIA_PAYPAL
  TRUSTLY_VIA_PAYPAL
  TWINT_VIA_PAYPAL
  US_BANK_ACCOUNT
  VENMO_ACCOUNT
  VERKKOPANKKI_VIA_PAYPAL
  VIPPS_VIA_PAYPAL
  WECHAT_PAY_VIA_PAYPAL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

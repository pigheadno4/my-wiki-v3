<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-origin-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodOriginType

Enum · GraphQL API

A value identifying the third-party origin from which a customer provided their payment method.

## Values

- `APPLE_PAY`
- `GOOGLE_PAY`
- `IN_STORE_READER`
- `MASTERPASS`
- `META_CHECKOUT`
- `NETWORK_TOKEN`
- `PAYPAL`
- `SAMSUNG_PAY` — deprecated since 2024-10-30
- `VISA_CHECKOUT` — deprecated since 2026-02-03

## Used by

- [PaymentMethodOrigin](/braintree/graphql/reference/types/payment-method-origin) — Object; type

## GraphQL definition

```graphql
enum PaymentMethodOriginType {
  APPLE_PAY
  GOOGLE_PAY
  IN_STORE_READER
  MASTERPASS
  META_CHECKOUT
  NETWORK_TOKEN
  PAYPAL
  SAMSUNG_PAY @deprecated(reason: "Samsung is no longer supported.")
  VISA_CHECKOUT @deprecated(reason: "Visa Checkout is no longer supported.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

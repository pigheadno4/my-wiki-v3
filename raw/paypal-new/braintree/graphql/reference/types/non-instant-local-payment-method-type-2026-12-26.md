<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/non-instant-local-payment-method-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# NonInstantLocalPaymentMethodType

Enum · GraphQL API

A value identifying the type of non-instant regional payment method.

## Values

- `BOLETOBANCARIO` — deprecated since 2024-12-12
- `MULTIBANCO`
- `OXXO`
- `OXXO_PAY`
- `TRUSTLY`

## Used by

- [NonInstantLocalPaymentContextInput](/braintree/graphql/reference/types/non-instant-local-payment-context-input) — Input; type

## GraphQL definition

```graphql
enum NonInstantLocalPaymentMethodType {
  BOLETOBANCARIO @deprecated(reason: "Boleto Bancário is no longer supported.")
  MULTIBANCO
  OXXO
  OXXO_PAY
  TRUSTLY
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

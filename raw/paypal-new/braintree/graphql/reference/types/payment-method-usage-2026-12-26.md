<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-usage.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodUsage

Enum · GraphQL API

Possible usages for payment methods.

## Values

- `MULTI_USE`
- `SINGLE_USE`

## Used by

- [CreateVenmoPaymentContextInput](/braintree/graphql/reference/types/create-venmo-payment-context-input) — Input; paymentMethodUsage
- [PaymentMethod](/braintree/graphql/reference/types/payment-method) — Object; usage
- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; paymentMethodUsage

## GraphQL definition

```graphql
enum PaymentMethodUsage {
  MULTI_USE
  SINGLE_USE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-intent.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoIntent

Enum · GraphQL API

The intended checkout flow communicated to the Venmo app.

## Values

- `CONTINUE`: Continue through the current checkout flow.
- `PAY_FROM_APP`: Initiate the transaction directly from the Venmo app.

## Used by

- [CreateVenmoPaymentContextInput](/braintree/graphql/reference/types/create-venmo-payment-context-input) — Input; intent
- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; intent

## GraphQL definition

```graphql
enum VenmoIntent {
  CONTINUE
  PAY_FROM_APP
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

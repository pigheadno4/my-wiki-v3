<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/customer-client.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomerClient

Enum · GraphQL API

Client the customer used to initiate the transaction.

## Values

- `DESKTOP`
- `MOBILE_APP`
- `MOBILE_WEB`
- `NATIVE_WEB`

## Used by

- [CreateVenmoPaymentContextInput](/braintree/graphql/reference/types/create-venmo-payment-context-input) — Input; customerClient
- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; customerClient

## GraphQL definition

```graphql
enum CustomerClient {
  DESKTOP
  MOBILE_APP
  MOBILE_WEB
  NATIVE_WEB
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

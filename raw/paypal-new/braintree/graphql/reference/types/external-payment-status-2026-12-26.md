<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/external-payment-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExternalPaymentStatus

Enum · GraphQL API

The type of payment status returned by external processors.

## Values

- `DECLINE`
- `ERROR`
- `REJECTED`
- `SUCCESS`

## Used by

- [ExternalPaymentResponseInput](/braintree/graphql/reference/types/external-payment-response-input) — Input; status

## GraphQL definition

```graphql
enum ExternalPaymentStatus {
  DECLINE
  ERROR
  REJECTED
  SUCCESS
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

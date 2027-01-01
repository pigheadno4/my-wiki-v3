<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-payment-context-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoPaymentContextStatus

Enum · GraphQL API

The status of the Venmo payment context.

## Values

- `APPROVED`: Venmo user has approved the payment.
- `CANCELED`: Venmo user has canceled the payment.
- `CREATED`: The Venmo payment context is created.
- `EXPIRED`: The window for payment has expired and the context was ended.
- `FAILED`: The payment failed and the context was ended.
- `SCANNED`: Venmo user has scanned the QR code.

## Used by

- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; status

## GraphQL definition

```graphql
enum VenmoPaymentContextStatus {
  APPROVED
  CANCELED
  CREATED
  EXPIRED
  FAILED
  SCANNED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

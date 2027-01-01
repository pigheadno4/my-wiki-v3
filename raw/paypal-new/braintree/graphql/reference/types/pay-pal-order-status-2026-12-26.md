<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-order-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalOrderStatus

Enum · GraphQL API

Information about a PayPal order.

## Values

- `APPROVED`: The customer approved the order through the PayPal wallet or another form of guest or unbranded payment.
- `COMPLETED`: The intent of the order was completed and a 'payments' resource was created.
- `CREATED`: The order was created.
- `PARTIALLY_COMPLETED`: Some of the lineItems within the order could not be successfully authorized or captured.
- `PAYER_ACTION_REQUIRED`: The order requires an action from the payer.
- `PENDING_APPROVAL`: The order was confirmed and the payer's action was completed but order approval processing from PayPal is pending.
- `SAVED`: The order was saved and persisted.
- `VOIDED`: All purchase units in the order are voided.

## Used by

- [PayPalOrderDetailsPayload](/braintree/graphql/reference/types/pay-pal-order-details-payload) — Object; status

## GraphQL definition

```graphql
enum PayPalOrderStatus {
  APPROVED
  COMPLETED
  CREATED
  PARTIALLY_COMPLETED
  PAYER_ACTION_REQUIRED
  PENDING_APPROVAL
  SAVED
  VOIDED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

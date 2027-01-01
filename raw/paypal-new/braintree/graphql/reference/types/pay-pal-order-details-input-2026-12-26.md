<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-order-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalOrderDetailsInput

Input · GraphQL API

Input fields for fetching the PayPal order status.

## Fields

- `orderId` (`ID!`) — required: The PayPal order ID.
- `merchantAccountId` (`ID`): Merchant Account ID.

## Used by

- [paypalOrderDetails](/braintree/graphql/reference/queries/paypal-order-details) — Query; input

## GraphQL definition

```graphql
input PayPalOrderDetailsInput {
  orderId: ID!
  merchantAccountId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

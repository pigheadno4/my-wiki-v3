<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-order-details-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalOrderDetailsPayload

Object · GraphQL API

Information about a PayPal order.

## Fields

- `status` (`PayPalOrderStatus`): The status of the PayPal order.
- `payerId` (`String`): The PayPal ID of the PayPal account.
- `experienceStatus` (`PayPalOrderExperienceStatus`): The current status of the PayPal checkout process in the order lifecycle.

## Used by

- [paypalOrderDetails](/braintree/graphql/reference/queries/paypal-order-details) — Query

## GraphQL definition

```graphql
type PayPalOrderDetailsPayload {
  status: PayPalOrderStatus
  payerId: String
  experienceStatus: PayPalOrderExperienceStatus
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

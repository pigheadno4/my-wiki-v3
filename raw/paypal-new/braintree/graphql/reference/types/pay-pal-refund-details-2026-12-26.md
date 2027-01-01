<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-refund-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRefundDetails

Object · GraphQL API

PayPal-specific refund details.

## Fields

- `refundId` (`String`): The PayPal refund ID.
- `refundedFee` (`MonetaryAmount`): Refunded transaction fee charged by PayPal.
- `description` (`String`): The description of this refund.
- `reason` (`String`): The reason this refund was created.

## Used by

- [RefundPaymentMethodDetails](/braintree/graphql/reference/types/refund-payment-method-details) — Union; Union member

## GraphQL definition

```graphql
type PayPalRefundDetails {
  refundId: String
  refundedFee: MonetaryAmount
  description: String
  reason: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-local-payment-refund-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalLocalPaymentRefundDetails

Object · GraphQL API

PayPal local payment specific refund details.

## Fields

- `refundId` (`String`): The PayPal refund ID.
- `refundedFee` (`MonetaryAmount`): Refunded transaction fee charged by PayPal.

## Used by

- [RefundPaymentMethodDetails](/braintree/graphql/reference/types/refund-payment-method-details) — Union; Union member

## GraphQL definition

```graphql
type PayPalLocalPaymentRefundDetails {
  refundId: String
  refundedFee: MonetaryAmount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

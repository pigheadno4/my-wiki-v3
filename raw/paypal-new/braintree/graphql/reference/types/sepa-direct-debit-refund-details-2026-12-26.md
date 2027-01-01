<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sepa-direct-debit-refund-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SEPADirectDebitRefundDetails

Object · GraphQL API

Refund-related details for SEPA Direct Debit transactions.

## Fields

- `refundId` (`ID`): The SEPA Direct Debit refund ID.
- `refundedFee` (`MonetaryAmount`): Refunded transaction fee charged by SEPA Direct Debit.
- `paymentId` (`String`): PayPal V2 OrderId.

## Used by

- [RefundPaymentMethodDetails](/braintree/graphql/reference/types/refund-payment-method-details) — Union; Union member

## GraphQL definition

```graphql
type SEPADirectDebitRefundDetails {
  refundId: ID
  refundedFee: MonetaryAmount
  paymentId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

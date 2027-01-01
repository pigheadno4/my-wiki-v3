<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-installment-adjustment-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionInstallmentAdjustmentType

Enum · GraphQL API

Transaction Installment Adjustment type to indicate the reason for the adjustment.

## Values

- `DISPUTE`: Dispute.
- `REFUND`: Refund.

## Used by

- [TransactionInstallmentAdjustment](/braintree/graphql/reference/types/transaction-installment-adjustment) — Object; type

## GraphQL definition

```graphql
enum TransactionInstallmentAdjustmentType {
  DISPUTE
  REFUND
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

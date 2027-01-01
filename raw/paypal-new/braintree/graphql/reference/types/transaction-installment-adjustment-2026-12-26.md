<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-installment-adjustment.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionInstallmentAdjustment

Object · GraphQL API

Adjustment information.

## Fields

- `projectedDisbursementDate` (`Date`): The projected date for the funds associated with the adjustements to be disbursed.
- `actualDisbursementDate` (`Date`): The date that the funds associated with this adjustments were actually disbursed.
- `amount` (`Amount`): Adjustment amount for the installment.
- `type` (`TransactionInstallmentAdjustmentType!`) — non-null: Transaction Installment Adjustment type.

## Used by

- [TransactionInstallment](/braintree/graphql/reference/types/transaction-installment) — Object; adjustments

## GraphQL definition

```graphql
type TransactionInstallmentAdjustment {
  projectedDisbursementDate: Date
  actualDisbursementDate: Date
  amount: Amount
  type: TransactionInstallmentAdjustmentType!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

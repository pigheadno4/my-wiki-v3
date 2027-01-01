<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-installment.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionInstallment

Object · GraphQL API

Transaction Installment information.

## Fields

- `id` (`ID!`) — non-null: Installment ID.
- `projectedDisbursementDate` (`Date`): The projected date for the funds associated with this installment to be disbursed.
- `actualDisbursementDate` (`Date`): The date that the funds associated with this installment were actually disbursed.
- `amount` (`Amount`): Installment amount.The total transaction amount is split equally into each installment.
- `adjustments` (`[TransactionInstallmentAdjustment!]`): List of adjustments associated with the installment.

## Used by

- [TransactionInstallmentDetails](/braintree/graphql/reference/types/transaction-installment-details) — Object; installments

## GraphQL definition

```graphql
type TransactionInstallment {
  id: ID!
  projectedDisbursementDate: Date
  actualDisbursementDate: Date
  amount: Amount
  adjustments: [TransactionInstallmentAdjustment!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-installment-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionInstallmentDetails

Object · GraphQL API

Installment details for the transaction.

## Fields

- `count` (`String`): The installment count associated with the transaction.
- `installments` (`[TransactionInstallment!]`): List of installments associated with the transaction.

## Used by

- [Transaction](/braintree/graphql/reference/types/transaction) — Object; installmentDetails

## GraphQL definition

```graphql
type TransactionInstallmentDetails {
  count: String
  installments: [TransactionInstallment!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

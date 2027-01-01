<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-tax-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionTaxInput

Input · GraphQL API

Information related to taxes on the transaction.

## Fields

- `taxAmount` (`Amount`): Amount of tax that was included in the total transaction amount. Does not add to the total amount the payment method will be charged. *Required for Level 2 processing* unless `taxExempt` is `true`.
- `taxExempt` (`Boolean`): Whether the transaction should be considered eligible for tax exemption. *Required for Level 2 processing*.

## Used by

- [CaptureTransactionOptionsInput](/braintree/graphql/reference/types/capture-transaction-options-input) — Input; tax
- [InStoreTransactionInput](/braintree/graphql/reference/types/in-store-transaction-input) — Input; tax
- [PartialCaptureTransactionOptionsInput](/braintree/graphql/reference/types/partial-capture-transaction-options-input) — Input; tax
- [TransactionInput](/braintree/graphql/reference/types/transaction-input) — Input; tax

## GraphQL definition

```graphql
input TransactionTaxInput {
  taxAmount: Amount
  taxExempt: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

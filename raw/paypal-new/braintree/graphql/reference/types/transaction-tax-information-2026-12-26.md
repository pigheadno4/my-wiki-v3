<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-tax-information.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionTaxInformation

Object · GraphQL API

Information related to taxes on the transaction.

## Fields

- `taxAmount` (`Amount`): The amount of tax that was included in the total transaction amount.
- `taxExempt` (`Boolean`): Whether the transaction should be considered eligible for tax exemption.

## Used by

- [Transaction](/braintree/graphql/reference/types/transaction) — Object; tax

## GraphQL definition

```graphql
type TransactionTaxInformation {
  taxAmount: Amount
  taxExempt: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

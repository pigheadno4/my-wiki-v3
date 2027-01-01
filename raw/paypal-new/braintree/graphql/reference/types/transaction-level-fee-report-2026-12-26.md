<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-level-fee-report.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionLevelFeeReport

Object · GraphQL API

The [transaction-level fee report](https://articles.braintreepayments.com/control-panel/reporting/transaction-level-fee-report) provides a breakdown of fees per individual transactions and refunds. This type is no longer in use; see `PaymentLevelFeeReport` instead.

## Fields

- `url` (`String`): The URL where you can access the requested report.

## Used by

- [Report](/braintree/graphql/reference/types/report) — Object; transactionLevelFees

## GraphQL definition

```graphql
type TransactionLevelFeeReport {
  url: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

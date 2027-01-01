<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-level-fee-report.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentLevelFeeReport

Object · GraphQL API

The [payment-level fee report (formerly known as the transaction-level fee report)](https://articles.braintreepayments.com/control-panel/reporting/transaction-level-fee-report) provides a breakdown of fees per individual payments (encompassing transactions and refunds).

## Fields

- `url` (`String`): The URL where the generated report is stored. Download the report from this URL.

## Used by

- [Report](/braintree/graphql/reference/types/report) — Object; paymentLevelFees

## GraphQL definition

```graphql
type PaymentLevelFeeReport {
  url: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

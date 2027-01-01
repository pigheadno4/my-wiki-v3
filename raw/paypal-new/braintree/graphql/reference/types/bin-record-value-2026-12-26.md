<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/bin-record-value.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BinRecordValue

Enum · GraphQL API

A boolean-like value that includes `UNKNOWN` in the case where the information isn't available.

## Values

- `NO`
- `UNKNOWN`
- `YES`

## Used by

- [BinRecord](/braintree/graphql/reference/types/bin-record) — Object; business, commercial, consumer, corporate, debit, durbinRegulated, healthcare, payroll, prepaid, prepaidReloadable, purchase

## GraphQL definition

```graphql
enum BinRecordValue {
  NO
  UNKNOWN
  YES
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

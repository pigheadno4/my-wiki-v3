<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-line-item-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionLineItemType

Enum · GraphQL API

Indicates whether a transaction line item is a debit (sale) or credit (refund).

## Values

- `CREDIT`
- `DEBIT`

## Used by

- [PaypalLineItem](/braintree/graphql/reference/types/paypal-line-item) — Object; type
- [PayPalLineItemInput](/braintree/graphql/reference/types/pay-pal-line-item-input) — Input; type
- [TransactionLineItem](/braintree/graphql/reference/types/transaction-line-item) — Object; kind
- [TransactionLineItemInput](/braintree/graphql/reference/types/transaction-line-item-input) — Input; kind
- [VenmoPaysheetLineItem](/braintree/graphql/reference/types/venmo-paysheet-line-item) — Object; type
- [VenmoPaysheetLineItemInput](/braintree/graphql/reference/types/venmo-paysheet-line-item-input) — Input; type

## GraphQL definition

```graphql
enum TransactionLineItemType {
  CREDIT
  DEBIT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

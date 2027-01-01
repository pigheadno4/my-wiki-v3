<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/line-item-upc.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LineItemUpc

Object · GraphQL API

UPC(Universal Product Code) of a line items.

## Fields

- `upcCode` (`String`): UPC code for the item. Minimum 6 characters, maximum 17 characters.
- `upcType` (`UpcType`): UPC type for the item.

## Used by

- [PaypalLineItem](/braintree/graphql/reference/types/paypal-line-item) — Object; upc
- [TransactionLineItem](/braintree/graphql/reference/types/transaction-line-item) — Object; upc

## GraphQL definition

```graphql
type LineItemUpc {
  upcCode: String
  upcType: UpcType
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

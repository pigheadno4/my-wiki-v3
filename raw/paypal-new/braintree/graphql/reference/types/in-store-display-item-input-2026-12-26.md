<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-display-item-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreDisplayItemInput

Input · GraphQL API

Input fields for an individual display item on an in-store reader.

## Fields

- `kind` (`DisplayItemType!`) — required: The display item type to be displayed on the in-store reader.
- `description` (`String`): The display item text to be displayed on the in-store reader. 35 character maximum.
- `quantity` (`Float`): The number of units for a CHARGE or DISCOUNT item. Must be greater than 0.
- `amount` (`Amount`): The total amount of a CHARGE or DISCOUNT item.

## Used by

- [RequestItemDisplayFromInStoreReaderInput](/braintree/graphql/reference/types/request-item-display-from-in-store-reader-input) — Input; displayItems

## GraphQL definition

```graphql
input InStoreDisplayItemInput {
  kind: DisplayItemType!
  description: String
  quantity: Float
  amount: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

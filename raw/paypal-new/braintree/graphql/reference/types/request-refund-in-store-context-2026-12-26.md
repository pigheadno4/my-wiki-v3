<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-refund-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestRefundInStoreContext

Object · GraphQL API

Reference object for an in-store refund request.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this refund request.
- `reader` (`InStoreReader`): The reader from which the refund was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the refund was requested. A status of COMPLETE does not indicate a successful payment.
- `refund` (`Refund`): The refund representing the refund on the payment method.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestRefundInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  refund: Refund
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

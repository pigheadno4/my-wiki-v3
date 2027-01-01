<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-firmware-update-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestFirmwareUpdateInStoreContext

Object · GraphQL API

Reference object for an in-store reader firmware update.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this firmware update request.
- `reader` (`InStoreReader`): The reader for which the firmware update was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the firmware update was requested.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestFirmwareUpdateInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

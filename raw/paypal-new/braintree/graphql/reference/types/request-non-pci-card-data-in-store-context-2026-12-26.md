<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-non-pci-card-data-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestNonPciCardDataInStoreContext

Object · GraphQL API

Reference object for an in-store reader non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card data request.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this card data request.
- `reader` (`InStoreReader`): The reader from which the card data was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the card data was requested.
- `cardData` (`NonPciCardData`): The non-pci data read from the card by the in-store reader.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestNonPciCardDataInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  cardData: NonPciCardData
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

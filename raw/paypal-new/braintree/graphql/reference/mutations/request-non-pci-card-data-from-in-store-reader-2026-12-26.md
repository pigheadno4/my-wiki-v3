<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/request-non-pci-card-data-from-in-store-reader.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# requestNonPciCardDataFromInStoreReader

Mutation · GraphQL API

Request an in-store reader to collect non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card data. Only supported on payment application versions >= 5.2.0.

## Authentication

- SERVER

## Input

- `input` (`RequestNonPciCardDataFromInStoreReaderInput!`) — required

## Returns [InStoreContextPayload](/braintree/graphql/reference/types/in-store-context-payload)

Top-level fields returned when requesting a state change on an in-store reader.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `inStoreContext` (`InStoreContext`) — deprecated since 2021-04-14: The in-store context created when an in-store flow is initiated.
- `id` (`ID!`) — non-null: A unique ID for this in-store context request.
- `reader` (`InStoreReader`): The reader associated with the in-store request.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created.

## Examples

### Request non pci card data from in store reader

Input fields for requesting non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card data from an in-store reader.

```graphql
mutation requestNonPciCardDataFromInStoreReader($input: RequestNonPciCardDataFromInStoreReaderInput!) {
  requestNonPciCardDataFromInStoreReader(input: $input) {
    clientMutationId
    inStoreContext {
      __typename
      id
      transaction {
        __typename
        id
        legacyId
      }
      refund {
        __typename
        id
        legacyId
      }
      reader {
        __typename
        id
      }
      status
    }
    id
    reader {
      __typename
      id
      name
      vendor {
        __typename
        ... on VerifoneVendor {
          __typename
          model
          osVersion
          serialNumber
        }
      }
      location {
        __typename
        id
      }
      status
      pairedAt
      lastSeenAt
      offlineSince
      softwareVersion
    }
    status
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

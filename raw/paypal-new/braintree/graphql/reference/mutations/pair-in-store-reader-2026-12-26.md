<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/pair-in-store-reader.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# pairInStoreReader

Mutation · GraphQL API

Pairs a Reader to an account and In-Store Location.

## Authentication

- SERVER

## Input

- `input` (`PairInStoreReaderInput!`) — required

## Returns [InStoreReaderPayload](/braintree/graphql/reference/types/in-store-reader-payload)

Top-level fields returned for an in-store reader.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `reader` (`InStoreReader`): The reader.

## Examples

### Pair in store reader

Input fields for pairing an in store reader.

```graphql
mutation pairInStoreReader($input: PairInStoreReaderInput!) {
  pairInStoreReader(input: $input) {
    clientMutationId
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
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pair-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PairInStoreReaderInput

Input · GraphQL API

Input fields for pairing an in store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `userCode` (`String!`) — required: Code displayed on Reader during pairing.
- `reader` (`InStoreReaderSetupInput!`) — required: Inputs for Reader.

## Used by

- [pairInStoreReader](/braintree/graphql/reference/mutations/pair-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input PairInStoreReaderInput {
  clientMutationId: String
  userCode: String!
  reader: InStoreReaderSetupInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

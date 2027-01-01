<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-magstripe-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeMagstripeCardInput

Input · GraphQL API

Top-level input fields for tokenizing a magstripe card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `magstripeCard` (`MagstripeCardInput!`) — required: Input fields for a magstripe card.
- `paymentReaderMetadata` (`PaymentReaderMetadataInput!`) — required: Metadata from the payment reader.

## Used by

- [tokenizeMagstripeCard](/braintree/graphql/reference/mutations/tokenize-magstripe-card) — Mutation; input

## GraphQL definition

```graphql
input TokenizeMagstripeCardInput {
  clientMutationId: String
  magstripeCard: MagstripeCardInput!
  paymentReaderMetadata: PaymentReaderMetadataInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

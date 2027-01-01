<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-emv-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeEmvCardInput

Input · GraphQL API

Top-level input fields for tokenizing an EMV card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `emvCard` (`EmvCardInput!`) — required: Input fields for an EMV card.
- `paymentReaderMetadata` (`PaymentReaderMetadataInput!`) — required: Metadata from the payment reader.

## Used by

- [tokenizeEmvCard](/braintree/graphql/reference/mutations/tokenize-emv-card) — Mutation; input

## GraphQL definition

```graphql
input TokenizeEmvCardInput {
  clientMutationId: String
  emvCard: EmvCardInput!
  paymentReaderMetadata: PaymentReaderMetadataInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

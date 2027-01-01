<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-dispute-file-evidence-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateDisputeFileEvidenceInput

Input · GraphQL API

Top-level input fields for adding file evidence to a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `disputeId` (`ID!`) — required: The ID of the dispute to be accepted.
- `category` (`DisputeFileEvidenceCategory`): The category for the evidence file.

## Used by

- [createDisputeFileEvidence](/braintree/graphql/reference/mutations/create-dispute-file-evidence) — Mutation; input

## GraphQL definition

```graphql
input CreateDisputeFileEvidenceInput {
  clientMutationId: String
  disputeId: ID!
  category: DisputeFileEvidenceCategory
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

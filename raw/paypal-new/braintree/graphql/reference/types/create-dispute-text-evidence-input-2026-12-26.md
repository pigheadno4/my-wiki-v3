<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-dispute-text-evidence-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateDisputeTextEvidenceInput

Input · GraphQL API

Top-level input fields for creating text evidence for a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `disputeId` (`ID!`) — required: The ID of the dispute to create the evidence for.
- `category` (`DisputeTextEvidenceCategory`): The category of the text evidence.
- `content` (`String!`) — required: The content of the text evidence.

## Used by

- [createDisputeTextEvidence](/braintree/graphql/reference/mutations/create-dispute-text-evidence) — Mutation; input

## GraphQL definition

```graphql
input CreateDisputeTextEvidenceInput {
  clientMutationId: String
  disputeId: ID!
  category: DisputeTextEvidenceCategory
  content: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

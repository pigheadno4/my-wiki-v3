<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-dispute-evidence-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteDisputeEvidenceInput

Input · GraphQL API

Input fields for deleting dispute evidence.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `evidenceId` (`ID!`) — required: The ID of the evidence to be deleted.
- `disputeId` (`ID!`) — required: The ID of the dispute that the evidence belongs to.

## Used by

- [deleteDisputeEvidence](/braintree/graphql/reference/mutations/delete-dispute-evidence) — Mutation; input

## GraphQL definition

```graphql
input DeleteDisputeEvidenceInput {
  clientMutationId: String
  evidenceId: ID!
  disputeId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

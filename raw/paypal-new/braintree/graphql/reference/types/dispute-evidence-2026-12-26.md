<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-evidence.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeEvidence

Interface · GraphQL API

Evidence provided by a merchant to respond to a dispute.

## Fields

- `id` (`ID!`) — non-null: Unique identifier.
- `legacyId` (`ID!`) — non-null: Legacy unique identifier.
- `createdAt` (`Timestamp`): Date and time when the evidence was created with Braintree.
- `sentToProcessorAt` (`Timestamp`): Date and time when the evidence was sent to the processor.
- `category` (`DisputeEvidenceCategory`): The evidence category.
## Possible types

- `DisputeFileEvidence`
- `DisputeTextEvidence`

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; evidence
- [DisputeFileEvidence](/braintree/graphql/reference/types/dispute-file-evidence) — Object; Implements
- [DisputeTextEvidence](/braintree/graphql/reference/types/dispute-text-evidence) — Object; Implements

## GraphQL definition

```graphql
interface DisputeEvidence {
  id: ID!
  legacyId: ID!
  createdAt: Timestamp
  sentToProcessorAt: Timestamp
  category: DisputeEvidenceCategory
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

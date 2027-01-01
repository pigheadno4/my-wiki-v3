<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-text-evidence.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeTextEvidence

Object · GraphQL API

Text evidence supporting a dispute case.

## Fields

- `id` (`ID!`) — non-null: Unique identifier.
- `legacyId` (`ID!`) — non-null: Legacy unique identifier.
- `createdAt` (`Timestamp`): Date and time at which the evidence was created with Braintree.
- `sentToProcessorAt` (`Timestamp`): Date and time at which the evidence was sent to the processor.
- `comment` (`String`) — deprecated since 2021-02-03: The body for text evidence.
- `content` (`String`): The body for text evidence.
- `category` (`DisputeEvidenceCategory`): The evidence category.

## Used by

- [CreateDisputeTextEvidencePayload](/braintree/graphql/reference/types/create-dispute-text-evidence-payload) — Object; evidence
- [DisputeEvidence](/braintree/graphql/reference/types/dispute-evidence) — Interface; Possible type

## GraphQL definition

```graphql
type DisputeTextEvidence implements DisputeEvidence {
  id: ID!
  legacyId: ID!
  createdAt: Timestamp
  sentToProcessorAt: Timestamp
  comment: String @deprecated(reason: "Use `content` for name instead.")
  content: String
  category: DisputeEvidenceCategory
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

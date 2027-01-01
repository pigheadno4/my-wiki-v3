<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-file-evidence.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeFileEvidence

Object · GraphQL API

Images, files, or other evidence supporting a dispute case.

## Fields

- `id` (`ID!`) — non-null: Unique identifier.
- `legacyId` (`ID!`) — non-null: Legacy unique identifier.
- `createdAt` (`Timestamp`): Date and time at which the evidence was created with Braintree.
- `sentToProcessorAt` (`Timestamp`): Date and time at which the evidence was sent to the processor.
- `url` (`String`): A URL where you can retrieve the dispute evidence.
- `category` (`DisputeEvidenceCategory`): The evidence category.

## Used by

- [CreateDisputeFileEvidencePayload](/braintree/graphql/reference/types/create-dispute-file-evidence-payload) — Object; evidence
- [DisputeEvidence](/braintree/graphql/reference/types/dispute-evidence) — Interface; Possible type

## GraphQL definition

```graphql
type DisputeFileEvidence implements DisputeEvidence {
  id: ID!
  legacyId: ID!
  createdAt: Timestamp
  sentToProcessorAt: Timestamp
  url: String
  category: DisputeEvidenceCategory
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

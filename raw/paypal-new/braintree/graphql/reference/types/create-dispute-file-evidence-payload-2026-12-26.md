<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-dispute-file-evidence-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateDisputeFileEvidencePayload

Object · GraphQL API

Top-level field returned when creating file evidence for a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `evidence` (`DisputeFileEvidence`): The evidence object created.
- `dispute` (`Dispute`): Information about the dispute the evidence is attached to.

## Used by

- [createDisputeFileEvidence](/braintree/graphql/reference/mutations/create-dispute-file-evidence) — Mutation

## GraphQL definition

```graphql
type CreateDisputeFileEvidencePayload {
  clientMutationId: String
  evidence: DisputeFileEvidence
  dispute: Dispute
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

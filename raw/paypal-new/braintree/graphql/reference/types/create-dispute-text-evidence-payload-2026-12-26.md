<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-dispute-text-evidence-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateDisputeTextEvidencePayload

Object · GraphQL API

Top-level field returned when creating text evidence for a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `evidence` (`DisputeTextEvidence`): The evidence object created.

## Used by

- [createDisputeTextEvidence](/braintree/graphql/reference/mutations/create-dispute-text-evidence) — Mutation

## GraphQL definition

```graphql
type CreateDisputeTextEvidencePayload {
  clientMutationId: String
  evidence: DisputeTextEvidence
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

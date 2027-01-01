<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-dispute-evidence-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteDisputeEvidencePayload

Object · GraphQL API

Top-level field returned when deleting evidence from a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteDisputeEvidence](/braintree/graphql/reference/mutations/delete-dispute-evidence) — Mutation

## GraphQL definition

```graphql
type DeleteDisputeEvidencePayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

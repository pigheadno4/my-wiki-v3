<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/finalize-dispute-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FinalizeDisputePayload

Object · GraphQL API

Top-level field returned when finalizing a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `dispute` (`Dispute`): Information about the dispute that was finalized.

## Used by

- [finalizeDispute](/braintree/graphql/reference/mutations/finalize-dispute) — Mutation

## GraphQL definition

```graphql
type FinalizeDisputePayload {
  clientMutationId: String
  dispute: Dispute
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

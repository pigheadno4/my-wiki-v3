<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/accept-dispute-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AcceptDisputePayload

Object · GraphQL API

Top-level field returned when accepting a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `dispute` (`Dispute`): Information about the dispute that was accepted.

## Used by

- [acceptDispute](/braintree/graphql/reference/mutations/accept-dispute) — Mutation

## GraphQL definition

```graphql
type AcceptDisputePayload {
  clientMutationId: String
  dispute: Dispute
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

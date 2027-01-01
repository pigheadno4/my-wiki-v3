<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/finalize-dispute-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FinalizeDisputeInput

Input · GraphQL API

Top-level input fields for finalizing a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `disputeId` (`ID!`) — required: The ID of the dispute to be finalized.

## Used by

- [finalizeDispute](/braintree/graphql/reference/mutations/finalize-dispute) — Mutation; input

## GraphQL definition

```graphql
input FinalizeDisputeInput {
  clientMutationId: String
  disputeId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/accept-dispute-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AcceptDisputeInput

Input · GraphQL API

Top-level input fields for accepting a dispute.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `disputeId` (`ID!`) — required: The ID of the dispute to be accepted.

## Used by

- [acceptDispute](/braintree/graphql/reference/mutations/accept-dispute) — Mutation; input

## GraphQL definition

```graphql
input AcceptDisputeInput {
  clientMutationId: String
  disputeId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

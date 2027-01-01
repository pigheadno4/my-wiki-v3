<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/submit-dispute-feedback-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SubmitDisputeFeedbackInput

Input · GraphQL API

Top-level input fields for submitting dispute feedback.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `externalTransactionId` (`ID!`) — required: The external processor's transaction ID.
- `amountDisputed` (`Amount`): The amount disputed.
- `disputeReason` (`DisputeReason!`) — required: The reason for the dispute.
- `disputeStatus` (`DisputeStatus!`) — required: The current status of the dispute.
- `disputeCreatedAt` (`Timestamp`): Timestamp when the dispute was received.

## Used by

- [submitDisputeFeedback](/braintree/graphql/reference/mutations/submit-dispute-feedback) — Mutation; input

## GraphQL definition

```graphql
input SubmitDisputeFeedbackInput {
  clientMutationId: String
  externalTransactionId: ID!
  amountDisputed: Amount
  disputeReason: DisputeReason!
  disputeStatus: DisputeStatus!
  disputeCreatedAt: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

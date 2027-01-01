<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/submit-dispute-feedback.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# submitDisputeFeedback

Mutation · GraphQL API

Submit feedback of a dispute.

## Authentication

- SERVER

## Input

- `input` (`SubmitDisputeFeedbackInput!`) — required

## Returns [SubmitFeedbackPayload](/braintree/graphql/reference/types/submit-feedback-payload)

Top-level output field from submitting a feedback of an evaluated transaction.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Submit dispute feedback

Top-level input fields for submitting dispute feedback.

```graphql
mutation submitDisputeFeedback($input: SubmitDisputeFeedbackInput!) {
  submitDisputeFeedback(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/submit-transaction-feedback.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# submitTransactionFeedback

Mutation · GraphQL API

Submit feedback of a transaction.

## Authentication

- SERVER

## Input

- `input` (`SubmitTransactionFeedbackInput!`) — required

## Returns [SubmitFeedbackPayload](/braintree/graphql/reference/types/submit-feedback-payload)

Top-level output field from submitting a feedback of an evaluated transaction.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Submit transaction feedback

Top-level input fields for submitting transaction feedback.

```graphql
mutation submitTransactionFeedback($input: SubmitTransactionFeedbackInput!) {
  submitTransactionFeedback(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

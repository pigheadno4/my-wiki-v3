<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/submit-feedback-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SubmitFeedbackPayload

Object · GraphQL API

Top-level output field from submitting a feedback of an evaluated transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [submitDisputeFeedback](/braintree/graphql/reference/mutations/submit-dispute-feedback) — Mutation
- [submitTransactionFeedback](/braintree/graphql/reference/mutations/submit-transaction-feedback) — Mutation

## GraphQL definition

```graphql
type SubmitFeedbackPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

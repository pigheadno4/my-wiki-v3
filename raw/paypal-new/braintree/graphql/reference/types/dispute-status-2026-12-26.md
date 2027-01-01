<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeStatus

Enum · GraphQL API

The status of the dispute.

## Values

- `ACCEPTED`
- `AUTO_ACCEPTED`
- `DISPUTED`
- `EXPIRED`
- `LOST`
- `OPEN`
- `UNDER_REVIEW`
- `WON`

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; status
- [DisputeStatusEvent](/braintree/graphql/reference/types/dispute-status-event) — Object; status
- [SearchDisputeStatusInput](/braintree/graphql/reference/types/search-dispute-status-input) — Input; in, is
- [SubmitDisputeFeedbackInput](/braintree/graphql/reference/types/submit-dispute-feedback-input) — Input; disputeStatus

## GraphQL definition

```graphql
enum DisputeStatus {
  ACCEPTED
  AUTO_ACCEPTED
  DISPUTED
  EXPIRED
  LOST
  OPEN
  UNDER_REVIEW
  WON
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

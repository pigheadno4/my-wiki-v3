<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-status-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeStatusEvent

Object · GraphQL API

A record of a status the dispute has passed through.

## Fields

- `disbursementDate` (`Date`): The date any funds associated with this event were disbursed.
- `status` (`DisputeStatus`): The status of the dispute.
- `timestamp` (`Timestamp`): Date and time when the status event occurred.
- `effectiveDate` (`Date`): The date the status event took effect.

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; statusHistory

## GraphQL definition

```graphql
type DisputeStatusEvent {
  disbursementDate: Date
  status: DisputeStatus
  timestamp: Timestamp
  effectiveDate: Date
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

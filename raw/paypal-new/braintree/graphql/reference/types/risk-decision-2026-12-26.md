<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/risk-decision.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RiskDecision

Enum · GraphQL API

The risk decision provides further context on how a transaction was scored for risk by Braintree.

## Values

- `APPROVE`
- `DECLINE`
- `NOT_EVALUATED`
- `REVIEW`

## Used by

- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; riskDecision
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; riskDecision
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; riskDecision
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; riskDecision
- [RiskData](/braintree/graphql/reference/types/risk-data) — Object; decision

## GraphQL definition

```graphql
enum RiskDecision {
  APPROVE
  DECLINE
  NOT_EVALUATED
  REVIEW
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

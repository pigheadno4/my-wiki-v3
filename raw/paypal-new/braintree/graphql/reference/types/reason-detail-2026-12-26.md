<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/reason-detail.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ReasonDetail

Object · GraphQL API

Detailed breakdown for how a single reason contributes to the score.

## Fields

- `code` (`String`): Code identifying one of the reasons for the decision.
- `weight` (`Float`): Relative contribution of this reason to the overall score, as a proportion between 0 and 1. The sum of all weights for a given score should not be more than 1.
- `rank` (`Int`): The explicit rank of this reason, independent of array order.

## Used by

- [RiskData](/braintree/graphql/reference/types/risk-data) — Object; reasonDetails

## GraphQL definition

```graphql
type ReasonDetail {
  code: String
  weight: Float
  rank: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

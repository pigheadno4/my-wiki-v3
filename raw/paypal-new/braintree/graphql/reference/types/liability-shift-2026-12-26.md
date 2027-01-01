<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/liability-shift.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LiabilityShift

Object · GraphQL API

A scenario detailing which party assumes liability for certain conditions in the event of a transaction being disputed.

## Fields

- `responsibleParty` (`LiabilityShiftResponsibleParty`): The party taking responsibility for liability.
- `conditions` (`[LiabilityShiftCondition!]`): The specific conditions under which the responsible party assumes liability, in the event of a chargeback.

## Used by

- [RiskData](/braintree/graphql/reference/types/risk-data) — Object; liabilityShift

## GraphQL definition

```graphql
type LiabilityShift {
  responsibleParty: LiabilityShiftResponsibleParty
  conditions: [LiabilityShiftCondition!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

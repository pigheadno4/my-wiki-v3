<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/liability-shift-responsible-party.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LiabilityShiftResponsibleParty

Enum · GraphQL API

If enrolled in Effortless Chargeback Protection, and in the event the transaction is disputed, these are the possible parties which can assume liability.

## Values

- `ISSUER`
- `PAYPAL`

## Used by

- [LiabilityShift](/braintree/graphql/reference/types/liability-shift) — Object; responsibleParty

## GraphQL definition

```graphql
enum LiabilityShiftResponsibleParty {
  ISSUER
  PAYPAL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

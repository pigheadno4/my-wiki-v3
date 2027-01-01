<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeType

Enum · GraphQL API

Type of dispute.

## Values

- `CHARGEBACK`
- `PRE_ARBITRATION`: A [second challenge to a charge](https://articles.braintreepayments.com/risk-and-security/chargebacks-retrievals/overview#pre-arbitrations), in the case that you have won an initial chargeback.
- `RETRIEVAL`

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; type
- [SearchDisputeTypeInput](/braintree/graphql/reference/types/search-dispute-type-input) — Input; in, is

## GraphQL definition

```graphql
enum DisputeType {
  CHARGEBACK
  PRE_ARBITRATION
  RETRIEVAL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

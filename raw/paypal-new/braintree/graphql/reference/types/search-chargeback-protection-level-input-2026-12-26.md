<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-chargeback-protection-level-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchChargebackProtectionLevelInput

Input · GraphQL API

Input fields for searching for a dispute with a given chargeback protection level.

Deprecated: Please use `SearchDisputeProtectionLevelInput` instead.

## Fields

- `is` (`ChargebackProtectionLevel`): The dispute's chargeback protection level is exactly this value.
- `in` (`[ChargebackProtectionLevel!]`): Dispute's chargeback protection level is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; chargebackProtectionLevel

## GraphQL definition

```graphql
input SearchChargebackProtectionLevelInput {
  is: ChargebackProtectionLevel
  in: [ChargebackProtectionLevel!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sca-exemption-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ScaExemptionType

Enum · GraphQL API

The type of Strong Customer Authentication Exemption.

## Values

- `LOW_VALUE`
- `SECURE_CORPORATE`
- `TRANSACTION_RISK_ANALYSIS`
- `TRUSTED_BENEFICIARY`

## Used by

- [CreditCardTransactionOptionsInput](/braintree/graphql/reference/types/credit-card-transaction-options-input) — Input; scaExemption
- [PerformThreeDSecureLookupInput](/braintree/graphql/reference/types/perform-three-d-secure-lookup-input) — Input; requestedExemptionType
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; scaExemptionRequested

## GraphQL definition

```graphql
enum ScaExemptionType {
  LOW_VALUE
  SECURE_CORPORATE
  TRANSACTION_RISK_ANALYSIS
  TRUSTED_BENEFICIARY
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

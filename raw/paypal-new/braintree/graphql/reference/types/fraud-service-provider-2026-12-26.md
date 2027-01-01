<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/fraud-service-provider.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FraudServiceProvider

Enum · GraphQL API

The fraud service provider used to generate the risk decision.

## Values

- `CHARGEBACK_PROTECTION`
- `EFFORTLESS_CHARGEBACK_PROTECTION`
- `FRAUD_PROTECTION`
- `FRAUD_PROTECTION_ADVANCED`
- `FRAUD_PROTECTION_ENTERPRISE`
- `FRAUD_PROTECTION_EXTERNAL`
- `FRAUD_PROTECTION_LITE`
- `KOUNT`

## Used by

- [RiskData](/braintree/graphql/reference/types/risk-data) — Object; fraudServiceProvider

## GraphQL definition

```graphql
enum FraudServiceProvider {
  CHARGEBACK_PROTECTION
  EFFORTLESS_CHARGEBACK_PROTECTION
  FRAUD_PROTECTION
  FRAUD_PROTECTION_ADVANCED
  FRAUD_PROTECTION_ENTERPRISE
  FRAUD_PROTECTION_EXTERNAL
  FRAUD_PROTECTION_LITE
  KOUNT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-transaction-risk-context-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalTransactionRiskContextInput

Input · GraphQL API

Input fields setting the PayPal transaction context for risk assessment. In order to use this, your PayPal account must be set up to use the PayPal SetTransactionContext feature.

## Fields

- `fields` (`[PayPalTransactionRiskContextDataFieldInput!]`): Provide a maximum of 100 fields.

## Used by

- [CreateTransactionRiskContextInput](/braintree/graphql/reference/types/create-transaction-risk-context-input) — Input; riskContext

## GraphQL definition

```graphql
input PayPalTransactionRiskContextInput {
  fields: [PayPalTransactionRiskContextDataFieldInput!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

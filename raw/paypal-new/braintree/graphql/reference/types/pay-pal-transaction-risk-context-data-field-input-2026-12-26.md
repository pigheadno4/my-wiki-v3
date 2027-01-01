<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-transaction-risk-context-data-field-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalTransactionRiskContextDataFieldInput

Input · GraphQL API

A key-value pair for a PayPal SetTransactionContext field.

## Fields

- `name` (`String`): The name of the field. Must correspond exactly to the PayPal key/field name.
- `value` (`String`): The value of the field. Maximum 4000 characters.

## Used by

- [PayPalTransactionRiskContextInput](/braintree/graphql/reference/types/pay-pal-transaction-risk-context-input) — Input; fields

## GraphQL definition

```graphql
input PayPalTransactionRiskContextDataFieldInput {
  name: String
  value: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

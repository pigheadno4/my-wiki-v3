<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/custom-actions-payment-method-field-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomActionsPaymentMethodFieldInput

Input · GraphQL API

Fields that are provided during tokenization and are presented to the invoked action to be consumed.

## Fields

- `name` (`String!`) — required: The name of this field. e.g. "accountNumber".
- `value` (`String!`) — required: The value of this field. e.g. "123456789".
- `displayValue` (`String!`) — required: The value displayed in the Control Panel or API. e.g. "*****6789".

## Used by

- [CustomActionsPaymentMethodInput](/braintree/graphql/reference/types/custom-actions-payment-method-input) — Input; fields

## GraphQL definition

```graphql
input CustomActionsPaymentMethodFieldInput {
  name: String!
  value: String!
  displayValue: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

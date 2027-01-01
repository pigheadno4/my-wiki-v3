<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/custom-actions-payment-method-field.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomActionsPaymentMethodField

Object · GraphQL API

Fields that are provided during tokenization and are presented to the invoked action to be consumed.

## Fields

- `name` (`String`): The name of this field, e.g. "accountNumber".
- `displayValue` (`String`): The value displayed in the Control Panel or API, e.g. "*****6789".

## Used by

- [CustomActionsPaymentMethodDetails](/braintree/graphql/reference/types/custom-actions-payment-method-details) — Object; fields

## GraphQL definition

```graphql
type CustomActionsPaymentMethodField {
  name: String
  displayValue: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

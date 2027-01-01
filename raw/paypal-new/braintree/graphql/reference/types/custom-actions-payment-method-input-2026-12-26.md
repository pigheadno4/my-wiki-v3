<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/custom-actions-payment-method-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomActionsPaymentMethodInput

Input · GraphQL API

Input fields for a Custom Actions payment method.

## Fields

- `actionName` (`String!`) — required: The action you wish to invoke when using the tokenized payment method.
- `fields` (`[CustomActionsPaymentMethodFieldInput!]!`) — required: Fields that your action requires.

## Used by

- [TokenizeCustomActionsPaymentMethodInput](/braintree/graphql/reference/types/tokenize-custom-actions-payment-method-input) — Input; customActionsPaymentMethod

## GraphQL definition

```graphql
input CustomActionsPaymentMethodInput {
  actionName: String!
  fields: [CustomActionsPaymentMethodFieldInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

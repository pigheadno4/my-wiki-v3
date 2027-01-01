<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/custom-actions-payment-method-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomActionsPaymentMethodDetails

Object · GraphQL API

Details about a custom actions payment method.

## Fields

- `actionName` (`String`): The action to be invoked when using the payment method.
- `fields` (`[CustomActionsPaymentMethodField!]`): Fields that your action requires.

## Used by

- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member
- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member

## GraphQL definition

```graphql
type CustomActionsPaymentMethodDetails {
  actionName: String
  fields: [CustomActionsPaymentMethodField!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

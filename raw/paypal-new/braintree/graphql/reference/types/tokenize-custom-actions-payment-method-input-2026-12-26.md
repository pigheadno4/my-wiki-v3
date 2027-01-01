<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-custom-actions-payment-method-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeCustomActionsPaymentMethodInput

Input · GraphQL API

Top-level input fields for tokenizing Custom Actions.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customActionsPaymentMethod` (`CustomActionsPaymentMethodInput!`) — required: Input fields for a Custom Actions payment method.

## Used by

- [tokenizeCustomActionsPaymentMethod](/braintree/graphql/reference/mutations/tokenize-custom-actions-payment-method) — Mutation; input

## GraphQL definition

```graphql
input TokenizeCustomActionsPaymentMethodInput {
  clientMutationId: String
  customActionsPaymentMethod: CustomActionsPaymentMethodInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

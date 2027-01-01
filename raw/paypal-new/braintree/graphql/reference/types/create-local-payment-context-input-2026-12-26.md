<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-local-payment-context-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateLocalPaymentContextInput

Input · GraphQL API

Top-level input fields for creating a local payment context.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentContext` (`LocalPaymentContextInput!`) — required: Input fields for creating a local payment context.

## Used by

- [createLocalPaymentContext](/braintree/graphql/reference/mutations/create-local-payment-context) — Mutation; input

## GraphQL definition

```graphql
input CreateLocalPaymentContextInput {
  clientMutationId: String
  paymentContext: LocalPaymentContextInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

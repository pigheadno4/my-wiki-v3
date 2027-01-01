<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-non-instant-local-payment-context-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateNonInstantLocalPaymentContextInput

Input · GraphQL API

Top-level input fields for creating a non-instant local payment context.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentContext` (`NonInstantLocalPaymentContextInput!`) — required: Input fields for creating a non-instant local payment context.

## Used by

- [createNonInstantLocalPaymentContext](/braintree/graphql/reference/mutations/create-non-instant-local-payment-context) — Mutation; input

## GraphQL definition

```graphql
input CreateNonInstantLocalPaymentContextInput {
  clientMutationId: String
  paymentContext: NonInstantLocalPaymentContextInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

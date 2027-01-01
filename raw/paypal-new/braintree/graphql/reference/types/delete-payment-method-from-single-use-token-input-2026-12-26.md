<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-payment-method-from-single-use-token-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeletePaymentMethodFromSingleUseTokenInput

Input · GraphQL API

Top-level input fields for deleting a payment method referenced by a single-use token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `singleUseTokenId` (`ID!`) — required: A single-use token ID referencing a payment method.

## Used by

- [deletePaymentMethodFromSingleUseToken](/braintree/graphql/reference/mutations/delete-payment-method-from-single-use-token) — Mutation; input

## GraphQL definition

```graphql
input DeletePaymentMethodFromSingleUseTokenInput {
  clientMutationId: String
  singleUseTokenId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

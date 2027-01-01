<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verify-payment-method-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerifyPaymentMethodInput

Input · GraphQL API

Top-level input field for verifying a multi-use payment method.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: ID of an existing multi-use payment method to be verified.
- `merchantAccountId` (`ID`): ID of the merchant account to use when verifying the payment method.

## Used by

- [verifyPaymentMethod](/braintree/graphql/reference/mutations/verify-payment-method) — Mutation; input

## GraphQL definition

```graphql
input VerifyPaymentMethodInput {
  clientMutationId: String
  paymentMethodId: ID!
  merchantAccountId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

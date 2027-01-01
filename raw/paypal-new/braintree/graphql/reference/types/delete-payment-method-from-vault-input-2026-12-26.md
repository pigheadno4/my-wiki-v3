<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-payment-method-from-vault-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeletePaymentMethodFromVaultInput

Input · GraphQL API

Top-level input fields for deleting a multi-use payment method from the vault.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: The ID of the multi-use payment method to be deleted.

## Used by

- [deletePaymentMethodFromVault](/braintree/graphql/reference/mutations/delete-payment-method-from-vault) — Mutation; input

## GraphQL definition

```graphql
input DeletePaymentMethodFromVaultInput {
  clientMutationId: String
  paymentMethodId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

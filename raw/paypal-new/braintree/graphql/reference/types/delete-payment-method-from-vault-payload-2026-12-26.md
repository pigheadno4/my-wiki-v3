<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-payment-method-from-vault-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeletePaymentMethodFromVaultPayload

Object · GraphQL API

Top-level output field from deleting a multi-use payment method.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deletePaymentMethodFromVault](/braintree/graphql/reference/mutations/delete-payment-method-from-vault) — Mutation

## GraphQL definition

```graphql
type DeletePaymentMethodFromVaultPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

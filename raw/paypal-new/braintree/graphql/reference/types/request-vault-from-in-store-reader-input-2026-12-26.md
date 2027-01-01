<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-vault-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestVaultFromInStoreReaderInput

Input · GraphQL API

Input fields for beginning the in-store charge flow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request a vault from.
- `verification` (`PaymentMethodVerificationOptionsInput`): Input fields that specify options for verifying the payment method before vaulting. Only applicable if the payment method is of a type that supports verification. For supported types, verification is performed by default. If the verification fails, the payment method will not be vaulted.
- `customerId` (`ID`): ID of the customer to associate the resulting multi-use payment method with.

## Used by

- [requestVaultFromInStoreReader](/braintree/graphql/reference/mutations/request-vault-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestVaultFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  verification: PaymentMethodVerificationOptionsInput
  customerId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

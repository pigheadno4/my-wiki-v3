<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-vault-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestVaultInStoreContext

Object · GraphQL API

Reference object for an in-store vault request.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this vault request.
- `reader` (`InStoreReader`): The reader from which the vault was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the vault was requested.
- `paymentMethod` (`PaymentMethod`): A payment method that has been stored in a merchant's vault and can be reused.
- `verification` (`Verification`): The verification that was run on the payment method prior to vaulting.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestVaultInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  paymentMethod: PaymentMethod
  verification: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

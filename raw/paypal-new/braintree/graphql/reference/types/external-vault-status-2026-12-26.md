<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/external-vault-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExternalVaultStatus

Enum · GraphQL API

A credit card's association with an external vault.

## Values

- `VAULTED`: The payment method for this transaction has been vaulted in an external vault.
- `WILL_VAULT`: The payment method has not been vaulted in an exernal vault, but it will be if this transaction is successfully processed.

## Used by

- [TransactionExternalVaultOptionsInput](/braintree/graphql/reference/types/transaction-external-vault-options-input) — Input; status

## GraphQL definition

```graphql
enum ExternalVaultStatus {
  VAULTED
  WILL_VAULT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

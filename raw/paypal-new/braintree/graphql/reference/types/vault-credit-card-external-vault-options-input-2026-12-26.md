<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/vault-credit-card-external-vault-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VaultCreditCardExternalVaultOptionsInput

Input · GraphQL API

Options used to indicate when a credit card is externally vaulted.

## Fields

- `verifyingNetworkTransactionId` (`String`): For use if this credit card is stored in an external vault. The network transaction ID of the first _transaction_ after which this credit card was stored in the external vault.
- `mastercardTransactionLinkId` (`String`): For use if this credit card is stored in an external vault. The mastercard transaction link ID of the first _transaction_ after which this credit card was stored in the external vault. It is recommended to pass `verifyingNetworkTransactionId` along with this field.

## Used by

- [VaultCreditCardInput](/braintree/graphql/reference/types/vault-credit-card-input) — Input; externalVault

## GraphQL definition

```graphql
input VaultCreditCardExternalVaultOptionsInput {
  verifyingNetworkTransactionId: String
  mastercardTransactionLinkId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

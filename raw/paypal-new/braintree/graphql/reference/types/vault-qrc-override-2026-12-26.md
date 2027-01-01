<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/vault-qrc-override.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VaultQRCOverride

Enum · GraphQL API

The override options for QR code vaulting.

## Values

- `HIDE_QRC`: Do not show QR code as a payment option, even if it is enabled.
- `SHOW_QRC_NO_VAULT`: If QR codes are enabled, show as a payment option, but do not vault.

## Used by

- [VaultInStorePaymentMethodAfterTransactingInput](/braintree/graphql/reference/types/vault-in-store-payment-method-after-transacting-input) — Input; qrcOverride

## GraphQL definition

```graphql
enum VaultQRCOverride {
  HIDE_QRC
  SHOW_QRC_NO_VAULT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

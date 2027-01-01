<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-reader-input-mode.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentReaderInputMode

Enum · GraphQL API

The input mode used on the payment reader to facilitate an in-store transaction.

## Values

- `CONTACT`
- `CONTACTLESS`
- `MAGSTRIPE`
- `MAGSTRIPE_FALLBACK`
- `VAULT`

## Used by

- [CardPresentOriginDetails](/braintree/graphql/reference/types/card-present-origin-details) — Object; inputMode
- [EmvCardOriginDetails](/braintree/graphql/reference/types/emv-card-origin-details) — Object; inputMode
- [PaymentReaderMetadataInput](/braintree/graphql/reference/types/payment-reader-metadata-input) — Input; inputMode

## GraphQL definition

```graphql
enum PaymentReaderInputMode {
  CONTACT
  CONTACTLESS
  MAGSTRIPE
  MAGSTRIPE_FALLBACK
  VAULT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

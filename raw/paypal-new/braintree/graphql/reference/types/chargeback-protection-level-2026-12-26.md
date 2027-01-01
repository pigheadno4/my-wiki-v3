<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/chargeback-protection-level.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ChargebackProtectionLevel

Enum · GraphQL API

The chargeback protection level indicates the transaction or dispute's protection status.

## Values

- `EFFORTLESS`: The transaction or dispute is protected by the effortless chargeback protection product.
- `NOT_PROTECTED`: The merchant has not enrolled any chargeback protection products, or the merchant is registered, but the transaction or dispute is not protected.
- `STANDARD`: The transaction or dispute is protected by the standard chargeback protection product.

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; chargebackProtectionLevel
- [SearchChargebackProtectionLevelInput](/braintree/graphql/reference/types/search-chargeback-protection-level-input) — Input; in, is

## GraphQL definition

```graphql
enum ChargebackProtectionLevel {
  EFFORTLESS
  NOT_PROTECTED
  STANDARD
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

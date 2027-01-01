<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-protection-level.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeProtectionLevel

Enum · GraphQL API

The Protection level indicates if dispute is eligible for protection through any feature enabled on your account.

## Values

- `CHARGEBACK_PROTECTION_TOOL`: The dispute is protected by the standard chargeback protection product.
- `EFFORTLESS_CHARGEBACK_PROTECTION_TOOL`: The dispute is protected by the effortless chargeback protection product.
- `NO_PROTECTION`: The merchant has not enrolled in any chargeback protection products, or the merchant is enrolled, but the dispute is not protected.

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; protectionLevel
- [SearchDisputeProtectionLevelInput](/braintree/graphql/reference/types/search-dispute-protection-level-input) — Input; in, is

## GraphQL definition

```graphql
enum DisputeProtectionLevel {
  CHARGEBACK_PROTECTION_TOOL
  EFFORTLESS_CHARGEBACK_PROTECTION_TOOL
  NO_PROTECTION
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

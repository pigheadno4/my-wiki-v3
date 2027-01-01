<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-capabilities.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountCapabilities

Object · GraphQL API

Capabilities that are enabled, supported, or active for this merchant account.

## Fields

- `supportsPublicDescriptors` (`Boolean`): Whether public descriptors are supported.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; capabilities

## GraphQL definition

```graphql
type MerchantAccountCapabilities {
  supportsPublicDescriptors: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

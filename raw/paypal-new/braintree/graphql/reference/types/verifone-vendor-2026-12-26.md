<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verifone-vendor.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerifoneVendor

Object · GraphQL API

Verifone specific in-store reader information.

## Fields

- `model` (`String`): Model name or number of reader.
- `osVersion` (`String`): Current OS version running on the reader.
- `serialNumber` (`String`): Vendor-specific device serial number.

## Used by

- [InStoreReaderVendor](/braintree/graphql/reference/types/in-store-reader-vendor) — Union; Union member

## GraphQL definition

```graphql
type VerifoneVendor {
  model: String
  osVersion: String
  serialNumber: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

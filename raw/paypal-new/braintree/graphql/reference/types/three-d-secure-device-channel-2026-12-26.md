<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-device-channel.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureDeviceChannel

Enum · GraphQL API

The 3D Secure device channel.

## Values

- `BROWSER`
- `SDK`: For transactions initiated with Cardinal Mobile SDK.
- `THREE_R_I`: For Merchant Initiated or 3RI transactions.

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; deviceChannel

## GraphQL definition

```graphql
enum ThreeDSecureDeviceChannel {
  BROWSER
  SDK
  THREE_R_I
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

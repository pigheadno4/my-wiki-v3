<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/client-sdk-metadata.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ClientSDKMetadata

Object · GraphQL API

Analytics data provided by a client SDK.

## Fields

- `platform` (`String`): Name of the platform.
- `sessionId` (`String`): Session ID on the device.
- `version` (`String`): Version of the client SDK.
- `integration` (`String`): Name of the client SDK integration type (e.g. dropin or custom).

## Used by

- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; clientSDKMetadata

## GraphQL definition

```graphql
type ClientSDKMetadata {
  platform: String
  sessionId: String
  version: String
  integration: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

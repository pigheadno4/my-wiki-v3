<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-app-switch-os-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalAppSwitchOsType

Enum · GraphQL API

OS type of the buyer's device.

## Values

- `ANDROID`: Google Android OS.
- `IOS`: Apple OS typically found in Apple mobile devices.
- `OTHER`: Any other OS type.

## Used by

- [PayPalAppSwitchNativeAppInput](/braintree/graphql/reference/types/pay-pal-app-switch-native-app-input) — Input; osType

## GraphQL definition

```graphql
enum PayPalAppSwitchOsType {
  ANDROID
  IOS
  OTHER
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

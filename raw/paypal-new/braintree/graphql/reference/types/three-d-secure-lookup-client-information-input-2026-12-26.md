<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-lookup-client-information-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureLookupClientInformationInput

Input · GraphQL API

Information about the client side lookup process.

## Fields

- `sdkVersion` (`String`): Version of the Braintree client-side SDK being used.
- `requestedThreeDSecureVersion` (`String`): Version of 3D Secure requested when performing the lookup.
- `issuerDeviceDataCollectionMillisecondsElapsed` (`Int`): Number of milliseconds taken for the issuer to collect device data.
- `issuerDeviceDataCollectionResult` (`Boolean`): Whether device data collection by the issuer succeeded.
- `threeDSecureServerDeviceDataCollectionMillisecondsElapsed` (`Int`): Number of milliseconds taken for the 3D Secure server to collect device data.

## Used by

- [PerformThreeDSecureLookupInput](/braintree/graphql/reference/types/perform-three-d-secure-lookup-input) — Input; clientInformation

## GraphQL definition

```graphql
input ThreeDSecureLookupClientInformationInput {
  sdkVersion: String
  requestedThreeDSecureVersion: String
  issuerDeviceDataCollectionMillisecondsElapsed: Int
  issuerDeviceDataCollectionResult: Boolean
  threeDSecureServerDeviceDataCollectionMillisecondsElapsed: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

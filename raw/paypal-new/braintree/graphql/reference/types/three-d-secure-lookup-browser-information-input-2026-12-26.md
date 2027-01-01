<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-lookup-browser-information-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureLookupBrowserInformationInput

Input · GraphQL API

Information about the cardholder's browser.

## Fields

- `javaEnabled` (`Boolean`): Whether the cardholder browser can execute Java.
- `javascriptEnabled` (`Boolean`): Whether the cardholder browser can execute JavaScript.
- `acceptHeader` (`String`): The exact content of the HTTP accept headers sent from the cardholder's browser.
- `language` (`String`): The browser language as defined in IETF BCP47.
- `colorDepth` (`Int`): The bit depth of the color palette for displaying images, in bits per pixel.
- `screenHeight` (`Int`): Total height of the cardholder's screen in pixels.
- `screenWidth` (`Int`): Total width of the cardholder's screen in pixels.
- `timeZone` (`Int`): Time difference between UTC time and the cardholder browser local time, in minutes.
- `userAgent` (`String`): The exact content of the HTTP user agent header.

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; browserInformation

## GraphQL definition

```graphql
input ThreeDSecureLookupBrowserInformationInput {
  javaEnabled: Boolean
  javascriptEnabled: Boolean
  acceptHeader: String
  language: String
  colorDepth: Int
  screenHeight: Int
  screenWidth: Int
  timeZone: Int
  userAgent: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

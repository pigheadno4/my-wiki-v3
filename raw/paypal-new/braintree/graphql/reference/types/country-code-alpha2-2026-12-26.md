<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/country-code-alpha2.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CountryCodeAlpha2

Scalar · GraphQL API

An [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code. Braintree only accepts [specific alpha-2 values](https://developers.braintreepayments.com/reference/general/countries#list-of-countries).

## Used by

- [ApplePayConfiguration](/braintree/graphql/reference/types/apple-pay-configuration) — Object; countryCode
- [ApplePayWebConfiguration](/braintree/graphql/reference/types/apple-pay-web-configuration) — Object; countryCode
- [GooglePayConfiguration](/braintree/graphql/reference/types/google-pay-configuration) — Object; countryCode
- [IndustryFlightInput](/braintree/graphql/reference/types/industry-flight-input) — Input; countryCode

## GraphQL definition

```graphql
scalar CountryCodeAlpha2
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-app-switch-mobile-web-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoAppSwitchMobileWebInput

Input · GraphQL API

Input fields for the venmo app switch information for mobile web.

## Fields

- `buyerUserAgent` (`String`): User agent string from the customer's browser.
- `isIncognito` (`Boolean`): Indicates whether the browser is being initiated in incognito/private browsing mode.

## Used by

- [VenmoAppSwitchContextInput](/braintree/graphql/reference/types/venmo-app-switch-context-input) — Input; mobileWeb

## GraphQL definition

```graphql
input VenmoAppSwitchMobileWebInput {
  buyerUserAgent: String
  isIncognito: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-app-switch-mobile-web.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoAppSwitchMobileWeb

Object · GraphQL API

Output fields for Venmo app switch context information for mobile web.

## Fields

- `buyerUserAgent` (`String`): User agent string from the customer's browser.
- `isIncognito` (`Boolean`): Indicates whether the transaction is being initiated in incognito/private browsing mode.

## Used by

- [VenmoAppSwitchContext](/braintree/graphql/reference/types/venmo-app-switch-context) — Object; mobileWeb

## GraphQL definition

```graphql
type VenmoAppSwitchMobileWeb {
  buyerUserAgent: String
  isIncognito: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

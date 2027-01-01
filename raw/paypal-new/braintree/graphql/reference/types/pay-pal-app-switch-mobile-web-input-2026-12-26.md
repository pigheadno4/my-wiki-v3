<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-app-switch-mobile-web-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalAppSwitchMobileWebInput

Input · GraphQL API

Input fields describing the mobile web environment initiating the checkout.

## Fields

- `buyerUserAgent` (`String`): User Agent of the buyer's browser, used to detect device and browser details.
- `returnFlow` (`PayPalAppSwitchReturnFlow`): Type of the return flow from the PayPal app back to the merchant website after payment approval.

## Used by

- [PayPalAppSwitchContextInput](/braintree/graphql/reference/types/pay-pal-app-switch-context-input) — Input; mobileWeb

## GraphQL definition

```graphql
input PayPalAppSwitchMobileWebInput {
  buyerUserAgent: String
  returnFlow: PayPalAppSwitchReturnFlow
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

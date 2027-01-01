<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-app-switch-context-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoAppSwitchContextInput

Input · GraphQL API

Input fields for the venmo app switch context information.

## Fields

- `mobileWeb` (`VenmoAppSwitchMobileWebInput`): Input fields for the Venmo app switch context information for mobile web.

## Used by

- [CreateVenmoPaymentContextInput](/braintree/graphql/reference/types/create-venmo-payment-context-input) — Input; appSwitchContext

## GraphQL definition

```graphql
input VenmoAppSwitchContextInput {
  mobileWeb: VenmoAppSwitchMobileWebInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

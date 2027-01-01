<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-app-switch-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoAppSwitchContext

Object · GraphQL API

Output fields for Venmo app switch context information.

## Fields

- `mobileWeb` (`VenmoAppSwitchMobileWeb`): Output fields for Venmo app switch context information for mobile web.

## Used by

- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; appSwitchContext

## GraphQL definition

```graphql
type VenmoAppSwitchContext {
  mobileWeb: VenmoAppSwitchMobileWeb
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

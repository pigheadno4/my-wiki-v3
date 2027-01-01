<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-app-switch-return-flow.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalAppSwitchReturnFlow

Enum · GraphQL API

Specifies how the buyer should be returned to the merchant website after approving the payment in the PayPal app.

## Values

- `AUTO`: Buyer is automatically redirected back to the merchant site after approval.
- `MANUAL`: Buyer will be prompted to manually navigate back to the merchant's site after approval.

## Used by

- [PayPalAppSwitchMobileWebInput](/braintree/graphql/reference/types/pay-pal-app-switch-mobile-web-input) — Input; returnFlow

## GraphQL definition

```graphql
enum PayPalAppSwitchReturnFlow {
  AUTO
  MANUAL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-payee-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalPayeeOptionsInput

Input · GraphQL API

Input fields for a PayPal account receiving transaction funds.

## Fields

- `email` (`String`): The email address associated with the payee PayPal account.

## Used by

- [AuthorizePayPalAccountOptionsInput](/braintree/graphql/reference/types/authorize-pay-pal-account-options-input) — Input; payee
- [ChargePayPalAccountOptionsInput](/braintree/graphql/reference/types/charge-pay-pal-account-options-input) — Input; payee

## GraphQL definition

```graphql
input PayPalPayeeOptionsInput {
  email: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

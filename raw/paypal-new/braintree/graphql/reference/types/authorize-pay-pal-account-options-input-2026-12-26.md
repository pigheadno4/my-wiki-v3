<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/authorize-pay-pal-account-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AuthorizePayPalAccountOptionsInput

Input · GraphQL API

Input fields for authorizing a PayPal account.

## Fields

- `customField` (`String`): Variable passed directly to PayPal for your own tracking purposes. Customers do not see this value.
- `description` (`String`): Description of the transaction that is displayed to customers in PayPal email receipts.
- `payee` (`PayPalPayeeOptionsInput`) — deprecated since 2019-10-07: This field is no longer supported.

## Used by

- [AuthorizePayPalAccountInput](/braintree/graphql/reference/types/authorize-pay-pal-account-input) — Input; options

## GraphQL definition

```graphql
input AuthorizePayPalAccountOptionsInput {
  customField: String
  description: String
  payee: PayPalPayeeOptionsInput @deprecated(reason: "This field is no longer supported.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

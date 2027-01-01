<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/charge-pay-pal-account-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ChargePayPalAccountOptionsInput

Input · GraphQL API

Input fields for creating a transaction with a PayPal account.

## Fields

- `customField` (`String`): Variable passed directly to PayPal for your own tracking purposes. Customers do not see this value.
- `description` (`String`): Description of the transaction that is displayed to customers in PayPal email receipts.
- `payee` (`PayPalPayeeOptionsInput`) — deprecated since 2019-10-07: This field is no longer supported.
- `selectedFinancingOption` (`SelectedPayPalFinancingOptionInput`) — deprecated since 2025-11-04: Buyer selected PayPal financing option.

## Used by

- [ChargePayPalAccountInput](/braintree/graphql/reference/types/charge-pay-pal-account-input) — Input; options

## GraphQL definition

```graphql
input ChargePayPalAccountOptionsInput {
  customField: String
  description: String
  payee: PayPalPayeeOptionsInput @deprecated(reason: "This field is no longer supported.")
  selectedFinancingOption: SelectedPayPalFinancingOptionInput @deprecated(reason: "This field is no longer supported.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/selected-pay-pal-financing-option-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SelectedPayPalFinancingOptionInput

Input · GraphQL API

Input fields indicating a selected financing option by a PayPal buyer.

Deprecated: SelectedPayPalFinancingOptionInput are no longer supported.

## Fields

- `term` (`Int!`) — required: Total number of payments over which to finance the transaction.
- `currencyCode` (`CurrencyCodeAlpha!`) — required: The currency code for the monthly payment and discount amount.
- `monthlyPayment` (`Amount!`) — required: The amount for each monthly payment.
- `discountPercentage` (`Percentage`): The percent discount off the total transaction amount due to the selected financing option.
- `discountAmount` (`Amount`): The amount reduced from the total transaction amount.

## Used by

- [ChargePayPalAccountOptionsInput](/braintree/graphql/reference/types/charge-pay-pal-account-options-input) — Input; selectedFinancingOption

## GraphQL definition

```graphql
input SelectedPayPalFinancingOptionInput {
  term: Int!
  currencyCode: CurrencyCodeAlpha!
  monthlyPayment: Amount!
  discountPercentage: Percentage
  discountAmount: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

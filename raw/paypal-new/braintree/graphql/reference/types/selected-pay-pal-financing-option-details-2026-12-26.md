<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/selected-pay-pal-financing-option-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SelectedPayPalFinancingOptionDetails

Object · GraphQL API

Details about a selected financing option by a PayPal buyer.

## Fields

- `term` (`Int`): Total number of payments over which to finance the transaction.
- `monthlyPayment` (`MonetaryAmount`): The amount for each monthly payment.
- `discountPercentage` (`Percentage`): The percent discount off the total transaction amount due to the selected financing option.
- `discountAmount` (`MonetaryAmount`): The amount reduced from the total transaction amount.

## Used by

- [PayPalAccountDetails](/braintree/graphql/reference/types/pay-pal-account-details) — Object; selectedFinancingOption
- [PayPalTransactionDetails](/braintree/graphql/reference/types/pay-pal-transaction-details) — Object; selectedFinancingOption

## GraphQL definition

```graphql
type SelectedPayPalFinancingOptionDetails {
  term: Int
  monthlyPayment: MonetaryAmount
  discountPercentage: Percentage
  discountAmount: MonetaryAmount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

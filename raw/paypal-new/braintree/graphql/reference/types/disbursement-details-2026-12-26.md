<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/disbursement-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisbursementDetails

Object · GraphQL API

Disbursement details contain information about how and when the transaction was disbursed, including timing and currency information. This field is only available if you have an eligible merchant account.

## Fields

- `date` (`Date`): The date that the funds associated with this transaction were disbursed.
- `amount` (`MonetaryAmount`): Amount of money disbursed in the settlement currency, which may be different than the transaction's [presentment currency](https://articles.braintreepayments.com/get-started/currencies).
- `exchangeRate` (`String`): The exchange rate from the presentment currency to the settlement currency. If the currencies are the same, this will be 1.
- `fundsHeld` (`Boolean`): Indicates whether funds have been withheld from a disbursement to the merchant's account.

## Used by

- [Refund](/braintree/graphql/reference/types/refund) — Object; disbursementDetails
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; disbursementDetails

## GraphQL definition

```graphql
type DisbursementDetails {
  date: Date
  amount: MonetaryAmount
  exchangeRate: String
  fundsHeld: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

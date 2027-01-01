<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/monetary-amount-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MonetaryAmountSearchInput

Input · GraphQL API

Input fields for searching for a transaction or refund amount.

## Fields

- `value` (`SearchRangeInput`): Find transactions for a given amount.
- `currencyIsoCode` (`SearchTextInput`) — deprecated since 2020-11-05: Find transactions with a given currency.
- `currencyCode` (`SearchTextInput`): Find transactions with a given currency.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; amountDisputed, amountWon
- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; amount
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; amount
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; amount

## GraphQL definition

```graphql
input MonetaryAmountSearchInput {
  value: SearchRangeInput
  currencyIsoCode: SearchTextInput @deprecated(reason: "Please use `currencyCode` instead.")
  currencyCode: SearchTextInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

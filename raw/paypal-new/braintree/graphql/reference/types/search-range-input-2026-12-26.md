<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-range-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchRangeInput

Input · GraphQL API

Input fields for searching for a range.

## Fields

- `is` (`String`): Field is exactly this value.
- `greaterThanOrEqualTo` (`String`): Field is greater than or equal to this value.
- `lessThanOrEqualTo` (`String`): Field is less than or equal to this value.

## Used by

- [MonetaryAmountSearchInput](/braintree/graphql/reference/types/monetary-amount-search-input) — Input; value
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; billingCyclesRemaining, daysPastDue, price

## GraphQL definition

```graphql
input SearchRangeInput {
  is: String
  greaterThanOrEqualTo: String
  lessThanOrEqualTo: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

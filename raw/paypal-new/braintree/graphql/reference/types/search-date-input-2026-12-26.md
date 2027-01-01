<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-date-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDateInput

Input · GraphQL API

Input fields for searching for a date. These ranges are precise to the day.

## Fields

- `greaterThanOrEqualTo` (`Date`): Date is greater than or equal to this value.
- `lessThanOrEqualTo` (`Date`): Date is less than or equal to this value.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; effectiveDate, receivedDate, replyByDate
- [DisputeTransactionSearchInput](/braintree/graphql/reference/types/dispute-transaction-search-input) — Input; disbursementDate
- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; disbursementDate, disputeReceivedDate
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; nextBillingDate
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; disbursementDate, disputeReceivedDate
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; disbursementDate, disputeReceivedDate

## GraphQL definition

```graphql
input SearchDateInput {
  greaterThanOrEqualTo: Date
  lessThanOrEqualTo: Date
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

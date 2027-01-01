<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-timestamp-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTimestampInput

Input · GraphQL API

Input fields for searching by timestamp. These ranges have the following properties: The lower bound is inclusive, the upper bound is exclusive, and one minute is always added to the upper bound. As an example, the results of searching for an object created between 12/17/2015 17:00 and 12/17/2015 18:00 will include objects created at the following times: 17:00:00, 17:35:24, and 18:00:59.

## Fields

- `greaterThanOrEqualTo` (`Timestamp`): Timestamp is greater than or equal to this value.
- `lessThanOrEqualTo` (`Timestamp`): Timestamp is less than this value.

## Used by

- [CustomerSearchInput](/braintree/graphql/reference/types/customer-search-input) — Input; createdAt
- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; createdAt
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; createdAt
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; createdAt
- [SearchPaymentStatusTransitionInput](/braintree/graphql/reference/types/search-payment-status-transition-input) — Input; authorizationExpiredAt, authorizedAt, failedAt, gatewayRejectedAt, processorDeclinedAt, settledAt, submittedForSettlementAt, voidedAt
- [SearchTransactionStatusTransitionInput](/braintree/graphql/reference/types/search-transaction-status-transition-input) — Input; failedAt, settledAt, submittedForSettlementAt, voidedAt
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; createdAt
- [VerificationSearchInput](/braintree/graphql/reference/types/verification-search-input) — Input; createdAt

## GraphQL definition

```graphql
input SearchTimestampInput {
  greaterThanOrEqualTo: Timestamp
  lessThanOrEqualTo: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

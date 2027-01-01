<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionStatus

Enum · GraphQL API

The current lifecycle state of a subscription.

## Values

- `ACTIVE`
- `CANCELED`
- `EXPIRED`
- `PAST_DUE`
- `PENDING`

## Used by

- [RecurringBillingSubscription](/braintree/graphql/reference/types/recurring-billing-subscription) — Object; status
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; status
- [RecurringBillingSubscriptionStatusEvent](/braintree/graphql/reference/types/recurring-billing-subscription-status-event) — Object; status

## GraphQL definition

```graphql
enum RecurringBillingSubscriptionStatus {
  ACTIVE
  CANCELED
  EXPIRED
  PAST_DUE
  PENDING
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

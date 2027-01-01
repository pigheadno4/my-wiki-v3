<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-descriptor.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionDescriptor

Object · GraphQL API

The dynamic information that appears on a customer's bank or credit card statement for a specific subscription.

## Fields

- `companyName` (`String`): The company name displayed on the statement (e.g., 'Spotify*Premium').
- `phoneNumber` (`String`): The customer service phone number displayed on customer bank statements.
- `url` (`URL`): The customer service URL or support website displayed on the statement.

## Used by

- [RecurringBillingSubscription](/braintree/graphql/reference/types/recurring-billing-subscription) — Object; descriptor

## GraphQL definition

```graphql
type RecurringBillingSubscriptionDescriptor {
  companyName: String
  phoneNumber: String
  url: URL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

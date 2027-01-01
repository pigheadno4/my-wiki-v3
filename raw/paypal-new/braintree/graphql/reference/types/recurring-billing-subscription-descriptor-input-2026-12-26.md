<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-descriptor-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionDescriptorInput

Input · GraphQL API

Input fields for dynamic descriptors that define what appears on a customer's credit card statement for subscriptions. Not all accounts have this enabled by default. If you receive error 92203, please contact support to enable dynamic descriptors.

## Fields

- `companyName` (`String`): The company name displayed on customer bank statements. Max 22 characters. The clearer the name, the lower the risk of chargebacks.
- `phoneNumber` (`String`): Contact phone number displayed on customer bank statements.
- `url` (`URL`): Customer service URL.

## Used by

- [CreateRecurringBillingSubscriptionInput](/braintree/graphql/reference/types/create-recurring-billing-subscription-input) — Input; descriptor
- [UpdateRecurringBillingSubscriptionInput](/braintree/graphql/reference/types/update-recurring-billing-subscription-input) — Input; descriptor

## GraphQL definition

```graphql
input RecurringBillingSubscriptionDescriptorInput {
  companyName: String
  phoneNumber: String
  url: URL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

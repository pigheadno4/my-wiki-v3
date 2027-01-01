<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-add-on-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateRecurringBillingSubscriptionPlanAddOnInput

Input · GraphQL API

Input for adding an add-on when creating a recurring billing subscription plan.

## Fields

- `addOnId` (`ID!`) — required: The ID of the add-on template to add to the plan.
- `amount` (`Amount`): The amount for this add-on.
- `name` (`String`): The name of the add-on.
- `description` (`String`): A description of the add-on.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Omit to inherit from the add-on template. Pass 0 to set as never expires.

## Used by

- [CreateRecurringBillingSubscriptionPlanInput](/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-input) — Input; addOns

## GraphQL definition

```graphql
input CreateRecurringBillingSubscriptionPlanAddOnInput {
  addOnId: ID!
  amount: Amount
  name: String
  description: String
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

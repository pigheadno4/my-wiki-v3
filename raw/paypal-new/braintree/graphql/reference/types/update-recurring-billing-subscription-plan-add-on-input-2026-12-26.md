<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-recurring-billing-subscription-plan-add-on-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateRecurringBillingSubscriptionPlanAddOnInput

Input · GraphQL API

Input for managing add-ons when updating a recurring billing subscription plan.

## Fields

- `action` (`UpdateModificationOperation!`) — required: The operation to perform.
- `addOnId` (`ID!`) — required: The ID of the add-on. For ADD, this is the template ID. For EDIT and REMOVE, this is the existing add-on ID on the plan.
- `amount` (`Amount`): The amount for this add-on.
- `name` (`String`): The name of the add-on.
- `description` (`String`): A description of the add-on.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. For ADD, omit to inherit from the template. For EDIT, omit to keep the current value. Pass 0 to set as never expires.

## Used by

- [UpdateRecurringBillingSubscriptionPlanInput](/braintree/graphql/reference/types/update-recurring-billing-subscription-plan-input) — Input; addOns

## GraphQL definition

```graphql
input UpdateRecurringBillingSubscriptionPlanAddOnInput {
  action: UpdateModificationOperation!
  addOnId: ID!
  amount: Amount
  name: String
  description: String
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

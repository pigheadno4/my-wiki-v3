<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-discount-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateRecurringBillingSubscriptionPlanDiscountInput

Input · GraphQL API

Input for adding a discount when creating a recurring billing subscription plan.

## Fields

- `discountId` (`ID!`) — required: The ID of the discount template to add to the plan.
- `amount` (`Amount`): The amount for this discount.
- `name` (`String`): The name of the discount.
- `description` (`String`): A description of the discount.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Omit to inherit from the discount template. Pass 0 to set as never expires.

## Used by

- [CreateRecurringBillingSubscriptionPlanInput](/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-input) — Input; discounts

## GraphQL definition

```graphql
input CreateRecurringBillingSubscriptionPlanDiscountInput {
  discountId: ID!
  amount: Amount
  name: String
  description: String
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

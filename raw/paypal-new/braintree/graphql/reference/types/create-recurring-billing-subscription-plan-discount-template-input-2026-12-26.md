<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-discount-template-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateRecurringBillingSubscriptionPlanDiscountTemplateInput

Input · GraphQL API

Top-level input fields for creating a recurring billing subscription plan discount template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `name` (`String!`) — required: The name of the discount.
- `description` (`String`): A description of the discount.
- `amount` (`Amount!`) — required: The discount amount.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Use 0 to indicate the discount never expires.

## Used by

- [createRecurringBillingSubscriptionPlanDiscountTemplate](/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-discount-template) — Mutation; input

## GraphQL definition

```graphql
input CreateRecurringBillingSubscriptionPlanDiscountTemplateInput {
  clientMutationId: String
  name: String!
  description: String
  amount: Amount!
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

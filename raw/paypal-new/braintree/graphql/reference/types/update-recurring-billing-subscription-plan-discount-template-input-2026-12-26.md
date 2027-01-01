<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-recurring-billing-subscription-plan-discount-template-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateRecurringBillingSubscriptionPlanDiscountTemplateInput

Input · GraphQL API

Top-level input fields for updating a recurring billing subscription plan discount template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `id` (`ID!`) — required: The discount's identifier.
- `name` (`String`): The name of the discount.
- `description` (`String`): A description of the discount.
- `amount` (`Amount`): The discount amount.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Use 0 to indicate the discount never expires.

## Used by

- [updateRecurringBillingSubscriptionPlanDiscountTemplate](/braintree/graphql/reference/mutations/update-recurring-billing-subscription-plan-discount-template) — Mutation; input

## GraphQL definition

```graphql
input UpdateRecurringBillingSubscriptionPlanDiscountTemplateInput {
  clientMutationId: String
  id: ID!
  name: String
  description: String
  amount: Amount
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

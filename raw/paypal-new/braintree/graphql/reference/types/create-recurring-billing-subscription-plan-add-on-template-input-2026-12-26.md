<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-recurring-billing-subscription-plan-add-on-template-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateRecurringBillingSubscriptionPlanAddOnTemplateInput

Input · GraphQL API

Top-level input fields for creating a recurring billing subscription plan add-on template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `name` (`String!`) — required: The name of the add-on.
- `description` (`String`): A description of the add-on.
- `amount` (`Amount!`) — required: The add-on amount.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Use 0 to indicate the add-on never expires.

## Used by

- [createRecurringBillingSubscriptionPlanAddOnTemplate](/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-add-on-template) — Mutation; input

## GraphQL definition

```graphql
input CreateRecurringBillingSubscriptionPlanAddOnTemplateInput {
  clientMutationId: String
  name: String!
  description: String
  amount: Amount!
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

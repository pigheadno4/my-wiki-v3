<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-add-on-template-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteRecurringBillingSubscriptionPlanAddOnTemplateInput

Input · GraphQL API

Top-level input fields for deleting a recurring billing subscription plan add-on template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `id` (`ID!`) — required: The add-on's identifier.

## Used by

- [deleteRecurringBillingSubscriptionPlanAddOnTemplate](/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan-add-on-template) — Mutation; input

## GraphQL definition

```graphql
input DeleteRecurringBillingSubscriptionPlanAddOnTemplateInput {
  clientMutationId: String
  id: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

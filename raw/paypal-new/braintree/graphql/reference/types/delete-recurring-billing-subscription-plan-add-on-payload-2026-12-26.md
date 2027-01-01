<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-add-on-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteRecurringBillingSubscriptionPlanAddOnPayload

Object · GraphQL API

The response object returned after deleting a recurring billing subscription plan add-on template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteRecurringBillingSubscriptionPlanAddOnTemplate](/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan-add-on-template) — Mutation

## GraphQL definition

```graphql
type DeleteRecurringBillingSubscriptionPlanAddOnPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plan-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlanPayload

Object · GraphQL API

The response object returned after a recurring billing subscription plan mutation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `plan` (`RecurringBillingSubscriptionPlan`): The plan that was created or updated.

## Used by

- [createRecurringBillingSubscriptionPlan](/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan) — Mutation
- [updateRecurringBillingSubscriptionPlan](/braintree/graphql/reference/mutations/update-recurring-billing-subscription-plan) — Mutation

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlanPayload {
  clientMutationId: String
  plan: RecurringBillingSubscriptionPlan
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

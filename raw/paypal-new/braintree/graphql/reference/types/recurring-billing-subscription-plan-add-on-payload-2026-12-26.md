<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-on-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlanAddOnPayload

Object · GraphQL API

The response object returned after a recurring billing subscription plan add-on template mutation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `addOn` (`RecurringBillingSubscriptionPlanAddOn`): The add-on that was created or updated.

## Used by

- [createRecurringBillingSubscriptionPlanAddOnTemplate](/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-add-on-template) — Mutation
- [updateRecurringBillingSubscriptionPlanAddOnTemplate](/braintree/graphql/reference/mutations/update-recurring-billing-subscription-plan-add-on-template) — Mutation

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlanAddOnPayload {
  clientMutationId: String
  addOn: RecurringBillingSubscriptionPlanAddOn
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

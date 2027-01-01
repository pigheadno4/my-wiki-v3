<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-discount-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteRecurringBillingSubscriptionPlanDiscountPayload

Object · GraphQL API

The response object returned after deleting a recurring billing subscription plan discount template.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteRecurringBillingSubscriptionPlanDiscountTemplate](/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan-discount-template) — Mutation

## GraphQL definition

```graphql
type DeleteRecurringBillingSubscriptionPlanDiscountPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

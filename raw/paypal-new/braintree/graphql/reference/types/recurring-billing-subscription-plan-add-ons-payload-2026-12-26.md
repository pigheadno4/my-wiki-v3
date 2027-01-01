<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-ons-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlanAddOnsPayload

Object · GraphQL API

The response object returned when querying recurring billing subscription plan add-ons.

## Fields

- `addOns` (`[RecurringBillingSubscriptionPlanAddOn!]`): A list of recurring billing subscription plan add-ons.

## Used by

- [recurringBillingSubscriptionPlanAddOns](/braintree/graphql/reference/queries/recurring-billing-subscription-plan-add-ons) — Query

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlanAddOnsPayload {
  addOns: [RecurringBillingSubscriptionPlanAddOn!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/queries/recurring-billing-subscription-plan-add-ons.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# recurringBillingSubscriptionPlanAddOns

Query · GraphQL API

Retrieve all recurring billing subscription plan add-ons.

## Authentication

- SERVER

## Input

This operation has no inputs.

## Returns [RecurringBillingSubscriptionPlanAddOnsPayload](/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-ons-payload)

The response object returned when querying recurring billing subscription plan add-ons.

### Returned fields

- `addOns` (`[RecurringBillingSubscriptionPlanAddOn!]`): A list of recurring billing subscription plan add-ons.

## Examples

### Recurring billing subscription plan add ons

Retrieve all recurring billing subscription plan add-ons.

```graphql
query recurringBillingSubscriptionPlanAddOns {
  recurringBillingSubscriptionPlanAddOns {
    addOns {
      __typename
      id
      legacyId
      name
      description
      amount
      numberOfBillingCycles
      createdAt
      updatedAt
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

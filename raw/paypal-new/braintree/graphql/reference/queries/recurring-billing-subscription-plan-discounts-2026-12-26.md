<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/queries/recurring-billing-subscription-plan-discounts.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# recurringBillingSubscriptionPlanDiscounts

Query · GraphQL API

Retrieve all recurring billing subscription plan discounts.

## Authentication

- SERVER

## Input

This operation has no inputs.

## Returns [RecurringBillingSubscriptionPlanDiscountsPayload](/braintree/graphql/reference/types/recurring-billing-subscription-plan-discounts-payload)

The response object returned when querying recurring billing subscription plan discounts.

### Returned fields

- `discounts` (`[RecurringBillingSubscriptionPlanDiscount!]`): A list of recurring billing subscription plan discounts.

## Examples

### Recurring billing subscription plan discounts

Retrieve all recurring billing subscription plan discounts.

```graphql
query recurringBillingSubscriptionPlanDiscounts {
  recurringBillingSubscriptionPlanDiscounts {
    discounts {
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

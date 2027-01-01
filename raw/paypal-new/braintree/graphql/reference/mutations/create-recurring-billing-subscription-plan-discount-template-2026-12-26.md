<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-discount-template.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# createRecurringBillingSubscriptionPlanDiscountTemplate

Mutation · GraphQL API

Creates a new recurring billing subscription plan discount template.

## Authentication

- SERVER

## Input

- `input` (`CreateRecurringBillingSubscriptionPlanDiscountTemplateInput!`) — required

## Returns [RecurringBillingSubscriptionPlanDiscountPayload](/braintree/graphql/reference/types/recurring-billing-subscription-plan-discount-payload)

The response object returned after a recurring billing subscription plan discount template mutation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `discount` (`RecurringBillingSubscriptionPlanDiscount`): The discount that was created or updated.

## Examples

### Create recurring billing subscription plan discount template

Top-level input fields for creating a recurring billing subscription plan discount template.

```graphql
mutation createRecurringBillingSubscriptionPlanDiscountTemplate($input: CreateRecurringBillingSubscriptionPlanDiscountTemplateInput!) {
  createRecurringBillingSubscriptionPlanDiscountTemplate(input: $input) {
    clientMutationId
    discount {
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

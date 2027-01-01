<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-add-on-template.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# createRecurringBillingSubscriptionPlanAddOnTemplate

Mutation · GraphQL API

Creates a new recurring billing subscription plan add-on template.

## Authentication

- SERVER

## Input

- `input` (`CreateRecurringBillingSubscriptionPlanAddOnTemplateInput!`) — required

## Returns [RecurringBillingSubscriptionPlanAddOnPayload](/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-on-payload)

The response object returned after a recurring billing subscription plan add-on template mutation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `addOn` (`RecurringBillingSubscriptionPlanAddOn`): The add-on that was created or updated.

## Examples

### Create recurring billing subscription plan add on template

Top-level input fields for creating a recurring billing subscription plan add-on template.

```graphql
mutation createRecurringBillingSubscriptionPlanAddOnTemplate($input: CreateRecurringBillingSubscriptionPlanAddOnTemplateInput!) {
  createRecurringBillingSubscriptionPlanAddOnTemplate(input: $input) {
    clientMutationId
    addOn {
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

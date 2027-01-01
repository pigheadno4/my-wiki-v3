<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/update-recurring-billing-subscription-plan-add-on-template.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# updateRecurringBillingSubscriptionPlanAddOnTemplate

Mutation · GraphQL API

Updates an existing recurring billing subscription plan add-on template.

## Authentication

- SERVER

## Input

- `input` (`UpdateRecurringBillingSubscriptionPlanAddOnTemplateInput!`) — required

## Returns [RecurringBillingSubscriptionPlanAddOnPayload](/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-on-payload)

The response object returned after a recurring billing subscription plan add-on template mutation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `addOn` (`RecurringBillingSubscriptionPlanAddOn`): The add-on that was created or updated.

## Examples

### Update recurring billing subscription plan add on template

Top-level input fields for updating a recurring billing subscription plan add-on template.

```graphql
mutation updateRecurringBillingSubscriptionPlanAddOnTemplate($input: UpdateRecurringBillingSubscriptionPlanAddOnTemplateInput!) {
  updateRecurringBillingSubscriptionPlanAddOnTemplate(input: $input) {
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

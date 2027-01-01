<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan-add-on-template.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# deleteRecurringBillingSubscriptionPlanAddOnTemplate

Mutation · GraphQL API

Deletes an existing recurring billing subscription plan add-on template.

## Authentication

- SERVER

## Input

- `input` (`DeleteRecurringBillingSubscriptionPlanAddOnTemplateInput!`) — required

## Returns [DeleteRecurringBillingSubscriptionPlanAddOnPayload](/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-add-on-payload)

The response object returned after deleting a recurring billing subscription plan add-on template.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Delete recurring billing subscription plan add on template

Top-level input fields for deleting a recurring billing subscription plan add-on template.

```graphql
mutation deleteRecurringBillingSubscriptionPlanAddOnTemplate($input: DeleteRecurringBillingSubscriptionPlanAddOnTemplateInput!) {
  deleteRecurringBillingSubscriptionPlanAddOnTemplate(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

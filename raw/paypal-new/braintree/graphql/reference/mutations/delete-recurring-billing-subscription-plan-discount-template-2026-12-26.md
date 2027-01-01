<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan-discount-template.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# deleteRecurringBillingSubscriptionPlanDiscountTemplate

Mutation · GraphQL API

Deletes an existing recurring billing subscription plan discount template.

## Authentication

- SERVER

## Input

- `input` (`DeleteRecurringBillingSubscriptionPlanDiscountTemplateInput!`) — required

## Returns [DeleteRecurringBillingSubscriptionPlanDiscountPayload](/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-discount-payload)

The response object returned after deleting a recurring billing subscription plan discount template.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Delete recurring billing subscription plan discount template

Top-level input fields for deleting a recurring billing subscription plan discount template.

```graphql
mutation deleteRecurringBillingSubscriptionPlanDiscountTemplate($input: DeleteRecurringBillingSubscriptionPlanDiscountTemplateInput!) {
  deleteRecurringBillingSubscriptionPlanDiscountTemplate(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-modification-operation.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateModificationOperation

Enum · GraphQL API

Operation type for updating recurring billing subscription modifications (add-ons and discounts).

## Values

- `ADD`
- `EDIT`
- `REMOVE`

## Used by

- [UpdateRecurringBillingSubscriptionPlanAddOnInput](/braintree/graphql/reference/types/update-recurring-billing-subscription-plan-add-on-input) — Input; action
- [UpdateRecurringBillingSubscriptionPlanDiscountInput](/braintree/graphql/reference/types/update-recurring-billing-subscription-plan-discount-input) — Input; action

## GraphQL definition

```graphql
enum UpdateModificationOperation {
  ADD
  EDIT
  REMOVE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

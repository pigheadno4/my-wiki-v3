<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-retain-existing-add-ons-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionRetainExistingAddOnsInput

Input · GraphQL API

Operations for add-ons when retaining existing modifications.

## Fields

- `add` (`[RecurringBillingSubscriptionAddOnInput!]`): Add-ons to add (by template ID).
- `edit` (`[RecurringBillingSubscriptionAddOnInput!]`): Add-ons to edit (by template ID; server resolves to instance).
- `remove` (`[ID!]`): IDs of add-on instances to remove.

## Used by

- [RecurringBillingSubscriptionRetainExistingModificationsInput](/braintree/graphql/reference/types/recurring-billing-subscription-retain-existing-modifications-input) — Input; addOns

## GraphQL definition

```graphql
input RecurringBillingSubscriptionRetainExistingAddOnsInput {
  add: [RecurringBillingSubscriptionAddOnInput!]
  edit: [RecurringBillingSubscriptionAddOnInput!]
  remove: [ID!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

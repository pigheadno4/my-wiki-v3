<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-discount-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionDiscountInput

Input · GraphQL API

Input fields for a discount on a subscription.

## Fields

- `discountId` (`ID!`) — required: Required. The discount template ID.
- `quantity` (`Int`): The quantity of this discount. Defaults to 1.
- `amount` (`Amount`): The amount for this discount.
- `numberOfBillingCycles` (`Int`): The number of times the billing cycle will be executed. Set to 0 to indicate the discount never expires (bills indefinitely). Valid range: 0-999.

## Used by

- [RecurringBillingSubscriptionReplaceExistingModificationsInput](/braintree/graphql/reference/types/recurring-billing-subscription-replace-existing-modifications-input) — Input; discounts
- [RecurringBillingSubscriptionRetainExistingDiscountsInput](/braintree/graphql/reference/types/recurring-billing-subscription-retain-existing-discounts-input) — Input; add, edit

## GraphQL definition

```graphql
input RecurringBillingSubscriptionDiscountInput {
  discountId: ID!
  quantity: Int
  amount: Amount
  numberOfBillingCycles: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

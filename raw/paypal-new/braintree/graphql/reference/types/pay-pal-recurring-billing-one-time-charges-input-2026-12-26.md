<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-recurring-billing-one-time-charges-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRecurringBillingOneTimeChargesInput

Input · GraphQL API

Charges due at the initial checkout for a recurring billing plan.

## Fields

- `oneTimeFeeAmount` (`Amount`): The one-time setup fee.
- `shippingAmount` (`Amount`): The shipping amount for the product.

## Used by

- [PayPalRecurringBillingPlanMetadataInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-plan-metadata-input) — Input; oneTimeCharges

## GraphQL definition

```graphql
input PayPalRecurringBillingOneTimeChargesInput {
  oneTimeFeeAmount: Amount
  shippingAmount: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

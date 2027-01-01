<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-recurring-billing-pricing-scheme-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRecurringBillingPricingSchemeInput

Input · GraphQL API

The pricing scheme for a recurring billing cycle.

## Fields

- `pricingModel` (`PayPalRecurringBillingPricingModel`): The type of pricing model used.
- `price` (`Amount`): The recurring charge amount.
- `reloadThresholdAmount` (`Amount`): The reload trigger threshold condition amount when the customer is charged.

## Used by

- [PayPalRecurringBillingCycleInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-cycle-input) — Input; pricingScheme

## GraphQL definition

```graphql
input PayPalRecurringBillingPricingSchemeInput {
  pricingModel: PayPalRecurringBillingPricingModel
  price: Amount
  reloadThresholdAmount: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

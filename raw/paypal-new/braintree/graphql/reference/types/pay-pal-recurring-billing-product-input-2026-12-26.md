<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-recurring-billing-product-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRecurringBillingProductInput

Input · GraphQL API

The optional product included in a recurring billing plan.

## Fields

- `description` (`String`): The description of the product.
- `quantity` (`Int`): The quantity of the product included.
- `price` (`Amount`): The unit price of the product.

## Used by

- [PayPalRecurringBillingPlanMetadataInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-plan-metadata-input) — Input; product

## GraphQL definition

```graphql
input PayPalRecurringBillingProductInput {
  description: String
  quantity: Int
  price: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

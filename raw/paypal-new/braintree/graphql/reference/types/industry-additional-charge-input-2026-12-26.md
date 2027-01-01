<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/industry-additional-charge-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IndustryAdditionalChargeInput

Input · GraphQL API

Input fields for industry data additional charges.

## Fields

- `kind` (`IndustryAdditionalChargeType!`) — required: The kind of charge.
- `amount` (`Amount!`) — required: The amount of the additional charge.

## Used by

- [IndustryLodgingInput](/braintree/graphql/reference/types/industry-lodging-input) — Input; additionalCharges

## GraphQL definition

```graphql
input IndustryAdditionalChargeInput {
  kind: IndustryAdditionalChargeType!
  amount: Amount!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

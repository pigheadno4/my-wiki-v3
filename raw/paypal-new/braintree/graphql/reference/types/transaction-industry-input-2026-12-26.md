<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-industry-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionIndustryInput

Input · GraphQL API

Input fields for industry data. Only one of the input fields may be provided.

## Fields

- `lodging` (`IndustryLodgingInput`): Input fields for lodging data.
- `cruise` (`IndustryCruiseInput`): Input fields for cruise data.
- `flight` (`IndustryFlightInput`): Input fields for flight data.

## Used by

- [CaptureTransactionOptionsInput](/braintree/graphql/reference/types/capture-transaction-options-input) — Input; industry
- [InStoreAuthorizationInput](/braintree/graphql/reference/types/in-store-authorization-input) — Input; industry
- [InStoreTransactionInput](/braintree/graphql/reference/types/in-store-transaction-input) — Input; industry
- [PartialCaptureTransactionOptionsInput](/braintree/graphql/reference/types/partial-capture-transaction-options-input) — Input; industry
- [TransactionInput](/braintree/graphql/reference/types/transaction-input) — Input; industry

## GraphQL definition

```graphql
input TransactionIndustryInput {
  lodging: IndustryLodgingInput
  cruise: IndustryCruiseInput
  flight: IndustryFlightInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

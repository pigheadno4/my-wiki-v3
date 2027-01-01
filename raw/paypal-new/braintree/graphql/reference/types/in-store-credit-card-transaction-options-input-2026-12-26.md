<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-credit-card-transaction-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreCreditCardTransactionOptionsInput

Input · GraphQL API

Input fields for creating an in-store transaction by authorizing or charging a credit card.

## Fields

- `paymentInitiatedAt` (`Timestamp`): The transaction date and time as reported by the in-store payment terminal.

## Used by

- [AuthorizeInStoreCreditCardInput](/braintree/graphql/reference/types/authorize-in-store-credit-card-input) — Input; options
- [ChargeInStoreCreditCardInput](/braintree/graphql/reference/types/charge-in-store-credit-card-input) — Input; options

## GraphQL definition

```graphql
input InStoreCreditCardTransactionOptionsInput {
  paymentInitiatedAt: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

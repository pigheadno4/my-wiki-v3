<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-credit-card-expiration-month-year-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchCreditCardExpirationMonthYearInput

Input · GraphQL API

Input fields for searching for payments by payment method snapshot credit card expiration date criteria.

## Fields

- `expirationMonth` (`String!`) — required: The month of the credit card expiration as MM.
- `expirationYear` (`String!`) — required: The year of the credit card expiration as YYYY.

## Used by

- [SearchCreditCardExpirationDateInput](/braintree/graphql/reference/types/search-credit-card-expiration-date-input) — Input; is, isNot

## GraphQL definition

```graphql
input SearchCreditCardExpirationMonthYearInput {
  expirationMonth: String!
  expirationYear: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

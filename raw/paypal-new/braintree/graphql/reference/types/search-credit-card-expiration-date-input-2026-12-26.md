<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-credit-card-expiration-date-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchCreditCardExpirationDateInput

Input · GraphQL API

Input fields for searching for payments by payment method snapshot credit card expiration date criteria.

## Fields

- `is` (`SearchCreditCardExpirationMonthYearInput`): Field is exactly this value.
- `isNot` (`SearchCreditCardExpirationMonthYearInput`): Field is not this value.

## Used by

- [SearchPaymentCreditCardDetailsInput](/braintree/graphql/reference/types/search-payment-credit-card-details-input) — Input; expirationDate

## GraphQL definition

```graphql
input SearchCreditCardExpirationDateInput {
  is: SearchCreditCardExpirationMonthYearInput
  isNot: SearchCreditCardExpirationMonthYearInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-credit-card-brand-code-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchCreditCardBrandCodeInput

Input · GraphQL API

Input fields for searching for payments by credit card brand.

## Fields

- `is` (`CreditCardBrandCode`): Credit card brand code is exactly this value.
- `in` (`[CreditCardBrandCode!]`): Credit card brand code is one of these values.

## Used by

- [SearchPaymentCreditCardDetailsInput](/braintree/graphql/reference/types/search-payment-credit-card-details-input) — Input; brandCode

## GraphQL definition

```graphql
input SearchCreditCardBrandCodeInput {
  is: CreditCardBrandCode
  in: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

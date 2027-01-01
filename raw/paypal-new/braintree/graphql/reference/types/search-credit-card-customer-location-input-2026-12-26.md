<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-credit-card-customer-location-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchCreditCardCustomerLocationInput

Input · GraphQL API

Input fields for searching for a transaction created with a give credit card customer location.

## Fields

- `is` (`CreditCardCustomerLocation`): The creditCardCustomerLocation is exactly this value.
- `in` (`[CreditCardCustomerLocation!]`): The creditCardCustomerLocation is one of these values.

## Used by

- [SearchPaymentCreditCardDetailsInput](/braintree/graphql/reference/types/search-payment-credit-card-details-input) — Input; customerLocation

## GraphQL definition

```graphql
input SearchCreditCardCustomerLocationInput {
  is: CreditCardCustomerLocation
  in: [CreditCardCustomerLocation!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

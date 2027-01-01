<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodDetails

Union · GraphQL API

A union of all possible payment method details. PaymentMethodDetails contain information for display purposes, payment method management, and processing.

## Possible types

- `CustomActionsPaymentMethodDetails`
- `CreditCardDetails`
- `PayPalAccountDetails`
- `SamsungPayCardDetails`
- `VenmoAccountDetails`
- `UsBankAccountDetails`
- `SEPADirectDebitAccountDetails`

## Used by

- [PaymentMethod](/braintree/graphql/reference/types/payment-method) — Object; details

## GraphQL definition

```graphql
union PaymentMethodDetails = CustomActionsPaymentMethodDetails | CreditCardDetails | PayPalAccountDetails | SamsungPayCardDetails | VenmoAccountDetails | UsBankAccountDetails | SEPADirectDebitAccountDetails
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

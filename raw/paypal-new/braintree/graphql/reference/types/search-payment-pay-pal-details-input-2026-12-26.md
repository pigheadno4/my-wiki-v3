<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-pay-pal-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentPayPalDetailsInput

Input · GraphQL API

Input fields for searching for payments by payment method snapshot PayPal details criteria.

## Fields

- `email` (`SearchTextInput`) — deprecated since 2023-04-12: The email address of the PayPal payer.
- `payerEmail` (`SearchTextInput`): The email address of the PayPal payer.
- `authorizationId` (`SearchTextInput`): The PayPal ID for the authorization.
- `paymentId` (`SearchTextInput`): The identification value of the payment within PayPal's API.

## Used by

- [SearchPaymentPaymentMethodSnapshotInput](/braintree/graphql/reference/types/search-payment-payment-method-snapshot-input) — Input; payPalDetails

## GraphQL definition

```graphql
input SearchPaymentPayPalDetailsInput {
  email: SearchTextInput @deprecated(reason: "This field is no longer supported. Please use `payerEmail` instead.")
  payerEmail: SearchTextInput
  authorizationId: SearchTextInput
  paymentId: SearchTextInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

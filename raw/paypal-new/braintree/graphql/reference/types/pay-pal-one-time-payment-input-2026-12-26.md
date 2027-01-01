<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-one-time-payment-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalOneTimePaymentInput

Input · GraphQL API

Input fields for a PayPal account for a One-Time payment.

## Fields

- `payerId` (`ID!`) — required: The PayPal payer ID.
- `paymentId` (`ID!`) — required: The PayPal payment ID. This ID is prefixed with "PAYID-".
- `paymentToken` (`ID`) — deprecated since 2025-05-07: The PayPal payment token, also known as an Express Checkout token. This token is prefixed with "EC-".

## Used by

- [TokenizePayPalOneTimePaymentInput](/braintree/graphql/reference/types/tokenize-pay-pal-one-time-payment-input) — Input; paypalOneTimePayment

## GraphQL definition

```graphql
input PayPalOneTimePaymentInput {
  payerId: ID!
  paymentId: ID!
  paymentToken: ID @deprecated(reason: "This field is no longer used to tokenize payments")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

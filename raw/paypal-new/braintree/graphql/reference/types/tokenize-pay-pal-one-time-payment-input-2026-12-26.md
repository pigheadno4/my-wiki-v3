<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-pay-pal-one-time-payment-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizePayPalOneTimePaymentInput

Input · GraphQL API

Top-level input fields for tokenizing a PayPal account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `merchantAccountId` (`ID`): Braintree merchant account ID associated with the PayPal account to be used for the One-Time payment tokenization.
- `paypalOneTimePayment` (`PayPalOneTimePaymentInput!`) — required: Input fields for a PayPal One-Time Payment.

## Used by

- [tokenizePayPalOneTimePayment](/braintree/graphql/reference/mutations/tokenize-pay-pal-one-time-payment) — Mutation; input

## GraphQL definition

```graphql
input TokenizePayPalOneTimePaymentInput {
  clientMutationId: String
  merchantAccountId: ID
  paypalOneTimePayment: PayPalOneTimePaymentInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/apple-payment-token-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ApplePaymentTokenInput

Input · GraphQL API

Apple Pay payment token details.

## Fields

- `paymentData` (`String!`) — required: The base64-encoded Apple Pay payment token data.
- `paymentInstrumentName` (`String`): The name of the card as it appears in the Apple Pay Wallet.
- `paymentNetwork` (`String!`) — required: The payment Network for the card.
- `transactionIdentifier` (`String`): A unique transaction identifier provided by Apple.

## Used by

- [TokenizeApplePayCardInput](/braintree/graphql/reference/types/tokenize-apple-pay-card-input) — Input; applePaymentToken

## GraphQL definition

```graphql
input ApplePaymentTokenInput {
  paymentData: String!
  paymentInstrumentName: String
  paymentNetwork: String!
  transactionIdentifier: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

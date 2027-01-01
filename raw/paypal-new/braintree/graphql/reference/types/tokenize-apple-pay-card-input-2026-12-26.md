<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-apple-pay-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeApplePayCardInput

Input · GraphQL API

Top-level input fields for tokenizing an Apple Pay card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `applePaymentToken` (`ApplePaymentTokenInput!`) — required: Input fields for an Apple Pay payment token.

## Used by

- [tokenizeApplePayCard](/braintree/graphql/reference/mutations/tokenize-apple-pay-card) — Mutation; input

## GraphQL definition

```graphql
input TokenizeApplePayCardInput {
  clientMutationId: String
  applePaymentToken: ApplePaymentTokenInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

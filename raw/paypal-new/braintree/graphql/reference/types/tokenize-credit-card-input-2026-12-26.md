<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-credit-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeCreditCardInput

Input · GraphQL API

Top-level input fields for tokenizing a credit card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `creditCard` (`CreditCardInput!`) — required: Input fields for a credit card.
- `options` (`TokenizeCreditCardOptionsInput`): Credit card tokenization options.

## Used by

- [tokenizeCreditCard](/braintree/graphql/reference/mutations/tokenize-credit-card) — Mutation; input

## GraphQL definition

```graphql
input TokenizeCreditCardInput {
  clientMutationId: String
  creditCard: CreditCardInput!
  options: TokenizeCreditCardOptionsInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

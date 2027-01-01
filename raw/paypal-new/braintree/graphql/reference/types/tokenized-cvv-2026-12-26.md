<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenized-cvv.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizedCvv

Object · GraphQL API

A single-use, tokenized value representing a CVV (card verification value), otherwise known as CSC or CVC. This cannot be charged or authorized, since it is not a payment method, but it can be used alongside a multi-use credit card payment method.

## Fields

- `id` (`ID!`) — non-null: Unique identifier for the tokenized CVV.

## Used by

- [TokenizeCvvPayload](/braintree/graphql/reference/types/tokenize-cvv-payload) — Object; tokenizedCvv

## GraphQL definition

```graphql
type TokenizedCvv {
  id: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

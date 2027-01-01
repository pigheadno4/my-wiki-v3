<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/generate-exchange-rate-quote-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GenerateExchangeRateQuoteInput

Input · GraphQL API

Input to generate a list of exchange rate quotes.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `quotes` (`[ExchangeRateQuoteInput!]!`) — required: Base and quote currency combinations for which the quote will be generated.

## Used by

- [generateExchangeRateQuote](/braintree/graphql/reference/mutations/generate-exchange-rate-quote) — Mutation; input

## GraphQL definition

```graphql
input GenerateExchangeRateQuoteInput {
  clientMutationId: String
  quotes: [ExchangeRateQuoteInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

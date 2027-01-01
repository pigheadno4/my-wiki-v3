<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/exchange-rate-quote-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExchangeRateQuotePayload

Object · GraphQL API

Exchange rate quotes for a specific customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `quotes` (`[ExchangeRateQuote!]`): Exchange rate quote details for each base and quote currency combination.

## Used by

- [generateExchangeRateQuote](/braintree/graphql/reference/mutations/generate-exchange-rate-quote) — Mutation

## GraphQL definition

```graphql
type ExchangeRateQuotePayload {
  clientMutationId: String
  quotes: [ExchangeRateQuote!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

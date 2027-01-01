<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/exchange-rate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExchangeRate

Scalar · GraphQL API

A value with more than one decimal place, representing an exchange rate between currencies. For example, `0.93014065558374`.
minLength: 3
pattern: `^\\d+[.]\\d+$`

## Used by

- [ExchangeRateQuote](/braintree/graphql/reference/types/exchange-rate-quote) — Object; exchangeRate, tradeRate

## GraphQL definition

```graphql
scalar ExchangeRate
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

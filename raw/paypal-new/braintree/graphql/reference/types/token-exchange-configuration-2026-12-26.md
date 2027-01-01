<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/token-exchange-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenExchangeConfiguration

Object · GraphQL API

Configuration for Token Exchange.

## Fields

- `enabled` (`Boolean`): Whether or not Direct Network Tokenization is enabled for the merchant.

## Used by

- [TokensOnDemandConfiguration](/braintree/graphql/reference/types/tokens-on-demand-configuration) — Object; tokenExchange

## GraphQL definition

```graphql
type TokenExchangeConfiguration {
  enabled: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

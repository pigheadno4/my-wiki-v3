<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokens-on-demand-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokensOnDemandConfiguration

Object · GraphQL API

Configuration for Tokens on Demand.

## Fields

- `enabled` (`Boolean`): Whether or not Tokens on Demand is enabled for the merchant.
- `tokenExchange` (`TokenExchangeConfiguration`): Configuration for Token Exchange.

## Used by

- [FastlaneConfiguration](/braintree/graphql/reference/types/fastlane-configuration) — Object; tokensOnDemand

## GraphQL definition

```graphql
type TokensOnDemandConfiguration {
  enabled: Boolean
  tokenExchange: TokenExchangeConfiguration
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

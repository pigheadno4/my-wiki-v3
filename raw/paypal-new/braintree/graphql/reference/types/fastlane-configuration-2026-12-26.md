<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/fastlane-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FastlaneConfiguration

Object · GraphQL API

Configuration for PayPal Fastlane.

## Fields

- `enabled` (`Boolean`): Whether or not Fastlane is enabled for the merchant.
- `tokensOnDemand` (`TokensOnDemandConfiguration`): Configuration for Tokens on Demand.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; fastlane

## GraphQL definition

```graphql
type FastlaneConfiguration {
  enabled: Boolean
  tokensOnDemand: TokensOnDemandConfiguration
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/meta-checkout-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MetaCheckoutConfiguration

Object · GraphQL API

Configuration for Meta Checkout.

## Fields

- `partnerId` (`String`): The Meta Checkout partner id.
- `partnerMerchantId` (`String`): The merchant identifier that must be supplied to Meta when onboarding a merchant for Meta Checkout.
- `supportedContainers` (`[String!]`): A list of supported container types for Meta Checkout.
- `acquirerCountryCode` (`String`): The acquirer country code used for Meta Checkout.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; metaCheckout

## GraphQL definition

```graphql
type MetaCheckoutConfiguration {
  partnerId: String
  partnerMerchantId: String
  supportedContainers: [String!]
  acquirerCountryCode: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

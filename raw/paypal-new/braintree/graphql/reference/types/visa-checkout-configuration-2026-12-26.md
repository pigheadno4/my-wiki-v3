<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/visa-checkout-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VisaCheckoutConfiguration

Object · GraphQL API

Configuration for Visa Checkout.

Deprecated: Visa Checkout is no longer supported.

## Fields

- `apiKey` (`String`): The Visa Checkout API key.
- `encryptionKey` (`String`): The Visa Checkout encryption key.
- `externalClientId` (`String`): The Visa Checkout external client ID.
- `supportedCardBrands` (`[CreditCardBrandCode!]`): A list of card brands supported by the merchant for Visa Checkout.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; visaCheckout

## GraphQL definition

```graphql
type VisaCheckoutConfiguration {
  apiKey: String
  encryptionKey: String
  externalClientId: String
  supportedCardBrands: [CreditCardBrandCode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

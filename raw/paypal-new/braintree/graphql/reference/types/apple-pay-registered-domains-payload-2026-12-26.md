<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/apple-pay-registered-domains-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ApplePayRegisteredDomainsPayload

Object · GraphQL API

Top-level fields returned when retrieving Apple Pay registered domains.

## Fields

- `registeredDomains` (`[String!]`): A list of domains that have been registered with Apple for Apple Pay.

## Used by

- [applePayRegisteredDomains](/braintree/graphql/reference/queries/apple-pay-registered-domains) — Query

## GraphQL definition

```graphql
type ApplePayRegisteredDomainsPayload {
  registeredDomains: [String!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

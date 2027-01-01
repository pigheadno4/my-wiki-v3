<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/queries/apple-pay-registered-domains.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# applePayRegisteredDomains

Query · GraphQL API

Retrieves a list of domains registered with Apple for Apple Pay.

## Authentication

- SERVER

## Input

This operation has no inputs.

## Returns [ApplePayRegisteredDomainsPayload](/braintree/graphql/reference/types/apple-pay-registered-domains-payload)

Top-level fields returned when retrieving Apple Pay registered domains.

### Returned fields

- `registeredDomains` (`[String!]`): A list of domains that have been registered with Apple for Apple Pay.

## Examples

### Apple pay registered domains

Retrieves a list of domains registered with Apple for Apple Pay.

```graphql
query applePayRegisteredDomains {
  applePayRegisteredDomains {
    registeredDomains
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

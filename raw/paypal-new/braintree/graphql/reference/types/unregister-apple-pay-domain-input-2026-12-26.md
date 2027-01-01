<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/unregister-apple-pay-domain-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UnregisterApplePayDomainInput

Input · GraphQL API

Input fields for unregistering a domain from Apple Pay.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `domain` (`String!`) — required: Domain to unregister from Apple Pay. Must be a domain name as defined by the Domain Name System (DNS), e.g. "example.com".

## Used by

- [unregisterApplePayDomain](/braintree/graphql/reference/mutations/unregister-apple-pay-domain) — Mutation; input

## GraphQL definition

```graphql
input UnregisterApplePayDomainInput {
  clientMutationId: String
  domain: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

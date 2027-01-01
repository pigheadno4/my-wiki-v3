<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/unregister-apple-pay-domain.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# unregisterApplePayDomain

Mutation · GraphQL API

Unregisters a domain from Apple Pay.

## Authentication

- SERVER

## Input

- `input` (`UnregisterApplePayDomainInput!`) — required

## Returns [UnregisterApplePayDomainPayload](/braintree/graphql/reference/types/unregister-apple-pay-domain-payload)

Top-level field returned when unregistering a domain from Apple Pay.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Unregister apple pay domain

Input fields for unregistering a domain from Apple Pay.

```graphql
mutation unregisterApplePayDomain($input: UnregisterApplePayDomainInput!) {
  unregisterApplePayDomain(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

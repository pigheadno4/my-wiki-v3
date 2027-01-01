<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/unregister-apple-pay-domain-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UnregisterApplePayDomainPayload

Object · GraphQL API

Top-level field returned when unregistering a domain from Apple Pay.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [unregisterApplePayDomain](/braintree/graphql/reference/mutations/unregister-apple-pay-domain) — Mutation

## GraphQL definition

```graphql
type UnregisterApplePayDomainPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

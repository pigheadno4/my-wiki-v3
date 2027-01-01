<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/register-apple-pay-domains-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RegisterApplePayDomainsPayload

Object · GraphQL API

Top-level fields returned after registering an Apple Pay domain.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [registerApplePayDomains](/braintree/graphql/reference/mutations/register-apple-pay-domains) — Mutation

## GraphQL definition

```graphql
type RegisterApplePayDomainsPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

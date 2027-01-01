<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-client-token-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateClientTokenPayload

Object · GraphQL API

Top-level fields returned when creating a client token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `clientToken` (`String`): A Base64 encoded string used to initialize client SDKs.

## Used by

- [createClientToken](/braintree/graphql/reference/mutations/create-client-token) — Mutation

## GraphQL definition

```graphql
type CreateClientTokenPayload {
  clientMutationId: String
  clientToken: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

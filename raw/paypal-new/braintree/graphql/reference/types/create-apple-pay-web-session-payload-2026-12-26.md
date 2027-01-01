<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-apple-pay-web-session-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateApplePayWebSessionPayload

Object · GraphQL API

Payload returned when creating an Apple Pay web session.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `merchantSessionIdentifier` (`String`): The Apple Pay session identifier.

## Used by

- [createApplePayWebSession](/braintree/graphql/reference/mutations/create-apple-pay-web-session) — Mutation

## GraphQL definition

```graphql
type CreateApplePayWebSessionPayload {
  clientMutationId: String
  merchantSessionIdentifier: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

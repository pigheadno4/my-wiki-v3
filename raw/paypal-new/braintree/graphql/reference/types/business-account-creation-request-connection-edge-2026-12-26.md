<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/business-account-creation-request-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BusinessAccountCreationRequestConnectionEdge

Object · GraphQL API

A BusinessAccountCreationRequest within a BusinessAccountCreationRequestConnection.

## Fields

- `cursor` (`String`): This BusinessAccountCreationRequest's location within the BusinessAccountCreationRequestConnection. Used for requesting additional pages.
- `node` (`BusinessAccountCreationRequest`): The business account creation request.

## Used by

- [BusinessAccountCreationRequestConnection](/braintree/graphql/reference/types/business-account-creation-request-connection) — Object; edges

## GraphQL definition

```graphql
type BusinessAccountCreationRequestConnectionEdge {
  cursor: String
  node: BusinessAccountCreationRequest
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

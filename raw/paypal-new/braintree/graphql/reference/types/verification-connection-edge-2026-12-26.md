<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verification-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerificationConnectionEdge

Object · GraphQL API

A verification within a VerificationConnection.

## Fields

- `cursor` (`String`): The verification's location within the VerificationConnection. Used for requesting additional pages.
- `node` (`Verification`): The verification.

## Used by

- [VerificationConnection](/braintree/graphql/reference/types/verification-connection) — Object; edges

## GraphQL definition

```graphql
type VerificationConnectionEdge {
  cursor: String
  node: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

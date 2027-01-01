<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verification-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerificationConnection

Object · GraphQL API

A paginated list of verifications.

## Fields

- `edges` (`[VerificationConnectionEdge]`): A list of verifications.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of verifications contained in `edges`.

## Used by

- [verifications](/braintree/graphql/reference/queries/verifications) — Query
- [PaymentMethod](/braintree/graphql/reference/types/payment-method) — Object; verifications
- [Search](/braintree/graphql/reference/types/search) — Object; verifications

## GraphQL definition

```graphql
type VerificationConnection {
  edges: [VerificationConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

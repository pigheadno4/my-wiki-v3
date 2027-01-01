<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/business-account-creation-request-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BusinessAccountCreationRequestConnection

Object · GraphQL API

A paginated list of BusinessAccountCreationRequests.

## Fields

- `edges` (`[BusinessAccountCreationRequestConnectionEdge]`): A list of BusinessAccountCreationRequests.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of BusinessAccountCreationRequests contained in `edges`.

## Used by

- [businessAccountCreationRequests](/braintree/graphql/reference/queries/business-account-creation-requests) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; businessAccountCreationRequests

## GraphQL definition

```graphql
type BusinessAccountCreationRequestConnection {
  edges: [BusinessAccountCreationRequestConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

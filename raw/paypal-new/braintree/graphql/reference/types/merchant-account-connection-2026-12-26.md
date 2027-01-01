<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountConnection

Object · GraphQL API

A paginated list of merchant accounts.

## Fields

- `edges` (`[MerchantAccountConnectionEdge]`): A list of merchant accounts.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of merchant accounts contained in `edges`.

## Used by

- [Merchant](/braintree/graphql/reference/types/merchant) — Object; merchantAccounts

## GraphQL definition

```graphql
type MerchantAccountConnection {
  edges: [MerchantAccountConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

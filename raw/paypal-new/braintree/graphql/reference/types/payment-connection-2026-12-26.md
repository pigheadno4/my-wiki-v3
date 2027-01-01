<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentConnection

Object · GraphQL API

A paginated list of transactions and refunds.

## Fields

- `edges` (`[PaymentConnectionEdge]`): A list of transactions and refunds.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of transactions and refunds contained in `edges`.

## Used by

- [payments](/braintree/graphql/reference/queries/payments) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; payments

## GraphQL definition

```graphql
type PaymentConnection {
  edges: [PaymentConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

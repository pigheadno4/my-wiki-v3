<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/customer-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomerConnectionEdge

Object · GraphQL API

A customer within a CustomerConnection.

## Fields

- `cursor` (`String`): This customer's location within the CustomerConnection. Used for requesting additional pages.
- `node` (`Customer`): The customer.

## Used by

- [CustomerConnection](/braintree/graphql/reference/types/customer-connection) — Object; edges

## GraphQL definition

```graphql
type CustomerConnectionEdge {
  cursor: String
  node: Customer
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

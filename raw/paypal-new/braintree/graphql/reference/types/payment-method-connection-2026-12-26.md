<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodConnection

Object · GraphQL API

A paginated list of payment methods.

## Fields

- `edges` (`[PaymentMethodConnectionEdge]`): A list of payment methods.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of payment methods contained in `edges`.

## Used by

- [Customer](/braintree/graphql/reference/types/customer) — Object; paymentMethods

## GraphQL definition

```graphql
type PaymentMethodConnection {
  edges: [PaymentMethodConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

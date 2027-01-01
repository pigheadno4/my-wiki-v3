<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodConnectionEdge

Object · GraphQL API

A payment method within a PaymentMethodConnection.

## Fields

- `cursor` (`String`): This payment method's location within the PaymentMethodConnection. Used for requesting additional pages.
- `node` (`PaymentMethod`): The payment method.

## Used by

- [PaymentMethodConnection](/braintree/graphql/reference/types/payment-method-connection) — Object; edges

## GraphQL definition

```graphql
type PaymentMethodConnectionEdge {
  cursor: String
  node: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

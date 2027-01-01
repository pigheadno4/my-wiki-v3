<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-customer-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteCustomerPayload

Object · GraphQL API

Top-level output field from deleting a customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteCustomer](/braintree/graphql/reference/mutations/delete-customer) — Mutation

## GraphQL definition

```graphql
type DeleteCustomerPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

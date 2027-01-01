<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-customer-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCustomerPayload

Object · GraphQL API

Top-level fields returned when updating a customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customer` (`Customer`): Information about the customer that was updated.

## Used by

- [updateCustomer](/braintree/graphql/reference/mutations/update-customer) — Mutation

## GraphQL definition

```graphql
type UpdateCustomerPayload {
  clientMutationId: String
  customer: Customer
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

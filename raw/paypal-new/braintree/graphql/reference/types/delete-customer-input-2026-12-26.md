<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-customer-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteCustomerInput

Input · GraphQL API

Top-level input fields for deleting a customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customerId` (`ID!`) — required: The ID of the customer to be deleted.

## Used by

- [deleteCustomer](/braintree/graphql/reference/mutations/delete-customer) — Mutation; input

## GraphQL definition

```graphql
input DeleteCustomerInput {
  clientMutationId: String
  customerId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

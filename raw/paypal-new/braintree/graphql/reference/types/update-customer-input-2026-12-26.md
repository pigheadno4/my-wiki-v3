<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-customer-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCustomerInput

Input · GraphQL API

Top-level field for updating a customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customerId` (`ID!`) — required: ID of the customer to be updated.
- `customer` (`CustomerInput`): Input fields for the updates to be made on the customer.

## Used by

- [updateCustomer](/braintree/graphql/reference/mutations/update-customer) — Mutation; input

## GraphQL definition

```graphql
input UpdateCustomerInput {
  clientMutationId: String
  customerId: ID!
  customer: CustomerInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

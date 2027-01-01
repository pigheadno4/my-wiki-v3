<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-customer-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateCustomerPayload

Object · GraphQL API

Top-level fields returned when creating a customer.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customer` (`Customer`): Information about the customer that was created. Can be used when vaulting payment methods or creating transactions to associate those objects.

## Used by

- [createCustomer](/braintree/graphql/reference/mutations/create-customer) — Mutation

## GraphQL definition

```graphql
type CreateCustomerPayload {
  clientMutationId: String
  customer: Customer
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

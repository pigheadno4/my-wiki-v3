<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-transaction-context-status-reason.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreTransactionContextStatusReason

Enum · GraphQL API

Additional information about an in-store charge or authorize context status.

## Values

- `PARTIALLY_AUTHORIZED`: The context was completed with a partially authorized transaction. Please note that partial authorizations are only supported on versions >= 5.0.0 of the in-store reader payment application.

## Used by

- [RequestAuthorizeInStoreContext](/braintree/graphql/reference/types/request-authorize-in-store-context) — Object; statusReason
- [RequestChargeInStoreContext](/braintree/graphql/reference/types/request-charge-in-store-context) — Object; statusReason

## GraphQL definition

```graphql
enum InStoreTransactionContextStatusReason {
  PARTIALLY_AUTHORIZED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

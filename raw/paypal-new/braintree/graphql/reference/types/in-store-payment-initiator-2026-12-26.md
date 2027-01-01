<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-payment-initiator.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStorePaymentInitiator

Enum · GraphQL API

The nature or characteristic of a transaction, including whether it is initiated by the merchant or the customer.

## Values

- `ESTIMATED`: Transactions that are initiated by the customer when the final amount of the transaction is not known at the time of authorization. Applicable for InStoreAuthorizationInput only.

## Used by

- [InStoreAuthorizationInput](/braintree/graphql/reference/types/in-store-authorization-input) — Input; paymentInitiator

## GraphQL definition

```graphql
enum InStorePaymentInitiator {
  ESTIMATED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

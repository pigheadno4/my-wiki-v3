<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-search-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentSearchType

Enum · GraphQL API

The type of a Payment, based primarily on implementing type.

## Values

- `DETACHED_REFUND`: Only use this field if you have processed [detached credits](https://articles.braintreepayments.com/control-panel/transactions/refunds-voids-credits#detached-credits). The payment is a Refund, and represents a refund of a transaction not processed through your Braintree account.
- `REFUND`: The payment is a Refund, and represents a refund of a transaction present in this Braintree account. Unless you have processed any [detached credits](https://articles.braintreepayments.com/control-panel/transactions/refunds-voids-credits#detached-credits), this type encompasses all refunds.
- `TRANSACTION`: The payment is a Transaction.

## Used by

- [SearchPaymentTypeInput](/braintree/graphql/reference/types/search-payment-type-input) — Input; in

## GraphQL definition

```graphql
enum PaymentSearchType {
  DETACHED_REFUND
  REFUND
  TRANSACTION
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

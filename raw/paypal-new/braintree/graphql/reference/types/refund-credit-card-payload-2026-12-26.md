<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-credit-card-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundCreditCardPayload

Object · GraphQL API

Top-level output field from creating a detached refund for a credit card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `refund` (`Refund`): The information about the created refund.

## Used by

- [refundCreditCard](/braintree/graphql/reference/mutations/refund-credit-card) — Mutation
- [refundInStoreCreditCard](/braintree/graphql/reference/mutations/refund-in-store-credit-card) — Mutation

## GraphQL definition

```graphql
type RefundCreditCardPayload {
  clientMutationId: String
  refund: Refund
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

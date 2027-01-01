<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-payment-method-from-single-use-token-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeletePaymentMethodFromSingleUseTokenPayload

Object · GraphQL API

Top-level output field from deleting a payment method referenced by a single-use token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deletePaymentMethodFromSingleUseToken](/braintree/graphql/reference/mutations/delete-payment-method-from-single-use-token) — Mutation

## GraphQL definition

```graphql
type DeletePaymentMethodFromSingleUseTokenPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

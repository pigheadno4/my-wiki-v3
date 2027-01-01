<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-non-instant-local-payment-context-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateNonInstantLocalPaymentContextPayload

Object · GraphQL API

The result of a request to make a non-instant local payment context.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentContext` (`LocalPaymentContext`): Details about the local payment context.

## Used by

- [createNonInstantLocalPaymentContext](/braintree/graphql/reference/mutations/create-non-instant-local-payment-context) — Mutation

## GraphQL definition

```graphql
type CreateNonInstantLocalPaymentContextPayload {
  clientMutationId: String
  paymentContext: LocalPaymentContext
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

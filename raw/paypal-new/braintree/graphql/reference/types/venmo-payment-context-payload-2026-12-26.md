<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-payment-context-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoPaymentContextPayload

Object · GraphQL API

Top-level fields returned when creating a Venmo payment context.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `venmoPaymentContext` (`VenmoPaymentContext`): The payment context object.

## Used by

- [createVenmoPaymentContext](/braintree/graphql/reference/mutations/create-venmo-payment-context) — Mutation

## GraphQL definition

```graphql
type VenmoPaymentContextPayload {
  clientMutationId: String
  venmoPaymentContext: VenmoPaymentContext
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

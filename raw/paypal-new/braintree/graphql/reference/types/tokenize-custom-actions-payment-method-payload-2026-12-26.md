<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-custom-actions-payment-method-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeCustomActionsPaymentMethodPayload

Object · GraphQL API

Top-level fields returned from tokenizing a CustomActionsPaymentMethod.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [tokenizeCustomActionsPaymentMethod](/braintree/graphql/reference/mutations/tokenize-custom-actions-payment-method) — Mutation

## GraphQL definition

```graphql
type TokenizeCustomActionsPaymentMethodPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

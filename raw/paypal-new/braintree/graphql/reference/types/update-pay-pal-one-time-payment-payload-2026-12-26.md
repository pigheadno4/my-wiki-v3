<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-pay-pal-one-time-payment-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdatePayPalOneTimePaymentPayload

Object · GraphQL API

The result of updating a PayPal one-time payment.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): The updated payment method containing the new payment method ID.

## Used by

- [updatePayPalOneTimePayment](/braintree/graphql/reference/mutations/update-pay-pal-one-time-payment) — Mutation

## GraphQL definition

```graphql
type UpdatePayPalOneTimePaymentPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

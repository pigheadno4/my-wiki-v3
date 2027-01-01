<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-credit-card-cardholder-name-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCreditCardCardholderNamePayload

Object · GraphQL API

Top-level fields returned when updating a multi-use credit card to a new cardholder name.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.
- `verification` (`Verification`): The verification that was run on the payment method prior to updating the cardholder name, if present.

## Used by

- [updateCreditCardCardholderName](/braintree/graphql/reference/mutations/update-credit-card-cardholder-name) — Mutation

## GraphQL definition

```graphql
type UpdateCreditCardCardholderNamePayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
  verification: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

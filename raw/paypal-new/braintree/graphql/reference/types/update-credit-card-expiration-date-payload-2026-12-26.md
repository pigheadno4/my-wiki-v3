<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-credit-card-expiration-date-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCreditCardExpirationDatePayload

Object · GraphQL API

Top-level fields returned when updating a multi-use credit card to a new expiration date.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.
- `verification` (`Verification`): The verification that was run on the payment method prior to updating the expiration date, if present.

## Used by

- [updateCreditCardExpirationDate](/braintree/graphql/reference/mutations/update-credit-card-expiration-date) — Mutation

## GraphQL definition

```graphql
type UpdateCreditCardExpirationDatePayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
  verification: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

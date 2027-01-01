<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verify-payment-method-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerifyPaymentMethodPayload

Object · GraphQL API

Top-level output field from verifying a payment method.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `verification` (`Verification`): The verification that was run on the payment method.

## Used by

- [verifyCreditCard](/braintree/graphql/reference/mutations/verify-credit-card) — Mutation
- [verifyPaymentMethod](/braintree/graphql/reference/mutations/verify-payment-method) — Mutation
- [verifyUsBankAccount](/braintree/graphql/reference/mutations/verify-us-bank-account) — Mutation

## GraphQL definition

```graphql
type VerifyPaymentMethodPayload {
  clientMutationId: String
  verification: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

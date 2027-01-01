<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-authentication-transaction-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureAuthenticationTransactionType

Enum · GraphQL API

Indicates the type of transaction for 3D Secure authentication.

## Values

- `ADD_CARD`
- `CARDHOLDER_VERIFICATION`
- `DELAYED_SHIPMENT`
- `INSTALLMENT`
- `MAINTAIN_CARD`
- `PAYMENT`
- `PAYMENT_WITH_MULTIPLE_MERCHANTS`
- `RECURRING`
- `SPLIT_SHIPMENT`

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; transactionType

## GraphQL definition

```graphql
enum ThreeDSecureAuthenticationTransactionType {
  ADD_CARD
  CARDHOLDER_VERIFICATION
  DELAYED_SHIPMENT
  INSTALLMENT
  MAINTAIN_CARD
  PAYMENT
  PAYMENT_WITH_MULTIPLE_MERCHANTS
  RECURRING
  SPLIT_SHIPMENT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

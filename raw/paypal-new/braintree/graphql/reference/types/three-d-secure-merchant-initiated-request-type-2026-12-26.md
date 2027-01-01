<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-merchant-initiated-request-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureMerchantInitiatedRequestType

Enum · GraphQL API

The 3D Secure Merchant Initiated Request Type.

## Values

- `DELAYED_SHIPMENT`
- `INSTALLMENT`
- `PAYMENT_WITH_MULTIPLE_MERCHANTS`
- `RECURRING`
- `SPLIT_SHIPMENT`

## Used by

- [ThreeDSecureMerchantInitiatedRequestInput](/braintree/graphql/reference/types/three-d-secure-merchant-initiated-request-input) — Input; requestType

## GraphQL definition

```graphql
enum ThreeDSecureMerchantInitiatedRequestType {
  DELAYED_SHIPMENT
  INSTALLMENT
  PAYMENT_WITH_MULTIPLE_MERCHANTS
  RECURRING
  SPLIT_SHIPMENT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/perform-three-d-secure-lookup-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PerformThreeDSecureLookupPayload

Object · GraphQL API

Top-level fields returned when performing a 3D Secure Lookup.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `threeDSecureLookupData` (`ThreeDSecureLookupData`): Data fields containing information from the MPI provider about the 3D Secure Lookup result.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [performThreeDSecureLookup](/braintree/graphql/reference/mutations/perform-three-dsecure-lookup) — Mutation

## GraphQL definition

```graphql
type PerformThreeDSecureLookupPayload {
  clientMutationId: String
  threeDSecureLookupData: ThreeDSecureLookupData
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

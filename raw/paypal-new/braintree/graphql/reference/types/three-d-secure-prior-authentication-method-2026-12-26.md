<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-prior-authentication-method.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecurePriorAuthenticationMethod

Enum · GraphQL API

The 3D Secure Prior Authentication Method.

## Values

- `AVS_VERIFIED`
- `CHALLENGE`
- `FRICTIONLESS`
- `OTHER_ISSUER_METHOD`

## Used by

- [ThreeDSecurePriorAuthenticationDetailsInput](/braintree/graphql/reference/types/three-d-secure-prior-authentication-details-input) — Input; authenticationMethod

## GraphQL definition

```graphql
enum ThreeDSecurePriorAuthenticationMethod {
  AVS_VERIFIED
  CHALLENGE
  FRICTIONLESS
  OTHER_ISSUER_METHOD
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

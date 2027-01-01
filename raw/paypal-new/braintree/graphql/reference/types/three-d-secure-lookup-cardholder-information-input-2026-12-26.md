<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-lookup-cardholder-information-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureLookupCardholderInformationInput

Input · GraphQL API

Additional information about the cardholder when authenticating through 3D Secure.

## Fields

- `billingAddress` (`ThreeDSecureLookupBillingAddressInput`): The billing address of the cardholder.

## Used by

- [PerformThreeDSecureLookupInput](/braintree/graphql/reference/types/perform-three-d-secure-lookup-input) — Input; cardholderInformation

## GraphQL definition

```graphql
input ThreeDSecureLookupCardholderInformationInput {
  billingAddress: ThreeDSecureLookupBillingAddressInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

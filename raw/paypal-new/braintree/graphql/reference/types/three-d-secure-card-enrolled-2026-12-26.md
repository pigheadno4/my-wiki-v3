<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-card-enrolled.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureCardEnrolled

Enum · GraphQL API

Indicates whether the card is enrolled in a 3D Secure program.

## Values

- `BYPASS`: Authentication has been bypassed. This status will be returned if you set up bypass rules with CardinalCommerce, and they are triggered.
- `ERROR`: There was an error in determining whether the card is enrolled in a 3D Secure program.
- `NO`: The card is not enrolled.
- `UNAVAILABLE`: The DS (directory server) or ACS (access control server) is not available for authentication at the time of the request.
- `YES`: The card is enrolled.

## Used by

- [ThreeDSecureAuthentication](/braintree/graphql/reference/types/three-d-secure-authentication) — Object; cardEnrolled
- [ThreeDSecureDetails](/braintree/graphql/reference/types/three-d-secure-details) — Object; cardEnrolled

## GraphQL definition

```graphql
enum ThreeDSecureCardEnrolled {
  BYPASS
  ERROR
  NO
  UNAVAILABLE
  YES
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

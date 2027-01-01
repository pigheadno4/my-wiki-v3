<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureConfiguration

Object · GraphQL API

Configuration for 3D Secure.

## Fields

- `cardinalAuthenticationJWT` (`String`): Authentication information for initializing Cardinal's songbird.js library.
- `cardinalSongbirdUrl` (`String`): The URL of the songbird javascript SDK used for 3D Secure.
- `cardinalSongbirdIdentityHash` (`String`): Value to use for the integrity attribute when loading the songbird SDK used for 3D Secure.

## Used by

- [CreditCardConfiguration](/braintree/graphql/reference/types/credit-card-configuration) — Object; threeDSecure

## GraphQL definition

```graphql
type ThreeDSecureConfiguration {
  cardinalAuthenticationJWT: String
  cardinalSongbirdUrl: String
  cardinalSongbirdIdentityHash: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

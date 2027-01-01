<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-authentication-status-indicator.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureAuthenticationStatusIndicator

Enum · GraphQL API

Indicates the current status of the 3D Secure authentication.

## Values

- `AUTHENTICATION_REJECTED`
- `CHALLENGE_REQUIRED_DECOUPLED_AUTHENTICATION`
- `CHALLENGE_REQUIRED_FOR_AUTHENTICATION`
- `FAILED_AUTHENTICATION`
- `INFORMATIONAL_CHALLENGE_PREFERENCE_ACKNOWLEDGED`
- `SUCCESSFUL_ATTEMPTS_TRANSACTION`
- `SUCCESSFUL_AUTHENTICATION`
- `UNABLE_TO_COMPLETE_AUTHENTICATION`

## Used by

- [ThreeDSecureAuthentication](/braintree/graphql/reference/types/three-d-secure-authentication) — Object; paresStatus, transactionStatus
- [ThreeDSecureDetails](/braintree/graphql/reference/types/three-d-secure-details) — Object; paresStatus, transactionStatus

## GraphQL definition

```graphql
enum ThreeDSecureAuthenticationStatusIndicator {
  AUTHENTICATION_REJECTED
  CHALLENGE_REQUIRED_DECOUPLED_AUTHENTICATION
  CHALLENGE_REQUIRED_FOR_AUTHENTICATION
  FAILED_AUTHENTICATION
  INFORMATIONAL_CHALLENGE_PREFERENCE_ACKNOWLEDGED
  SUCCESSFUL_ATTEMPTS_TRANSACTION
  SUCCESSFUL_AUTHENTICATION
  UNABLE_TO_COMPLETE_AUTHENTICATION
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

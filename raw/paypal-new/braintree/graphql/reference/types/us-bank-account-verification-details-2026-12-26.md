<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-verification-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountVerificationDetails

Object · GraphQL API

Information specific to verifications of US bank account payment methods.

## Fields

- `method` (`UsBankAccountVerificationMethod`): Type of US bank account verification performed.
- `verificationDeterminedAt` (`Timestamp`): Time at which the verification was determined to be successful or not. If successful, at this time the payment method will be marked `verified` and you will be able to charge it.

## Used by

- [VerificationDetails](/braintree/graphql/reference/types/verification-details) — Union; Union member

## GraphQL definition

```graphql
type UsBankAccountVerificationDetails {
  method: UsBankAccountVerificationMethod
  verificationDeterminedAt: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

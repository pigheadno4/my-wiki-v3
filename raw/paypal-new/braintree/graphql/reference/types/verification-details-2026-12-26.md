<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verification-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerificationDetails

Union · GraphQL API

A union of all possible verification details specific to the type of payment method being verified.

## Possible types

- `UsBankAccountVerificationDetails`
- `CreditCardVerificationDetails`

## Used by

- [Verification](/braintree/graphql/reference/types/verification) — Object; paymentMethodVerificationDetails

## GraphQL definition

```graphql
union VerificationDetails = UsBankAccountVerificationDetails | CreditCardVerificationDetails
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

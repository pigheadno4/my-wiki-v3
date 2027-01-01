<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/credit-card-verification-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreditCardVerificationDetails

Object · GraphQL API

Information specific to verifications of credit card payment methods.

## Fields

- `amount` (`MonetaryAmount`): The amount used when performing the verification. May be 0.

## Used by

- [VerificationDetails](/braintree/graphql/reference/types/verification-details) — Union; Union member

## GraphQL definition

```graphql
type CreditCardVerificationDetails {
  amount: MonetaryAmount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

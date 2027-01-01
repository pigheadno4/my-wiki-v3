<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-verification-add-on.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountVerificationAddOn

Enum · GraphQL API

Additional verifications for UsBankAccountVerificationMethod of type Network Check. See our [ACH guide](https://articles.braintreepayments.com/guides/payment-methods/ach#verification-methods).

## Values

- `CUSTOMER_VERIFICATION`: Additional verification via customer information.

## Used by

- [VaultUsBankAccountInput](/braintree/graphql/reference/types/vault-us-bank-account-input) — Input; verificationAddOns
- [VerifyUsBankAccountInput](/braintree/graphql/reference/types/verify-us-bank-account-input) — Input; verificationAddOns

## GraphQL definition

```graphql
enum UsBankAccountVerificationAddOn {
  CUSTOMER_VERIFICATION
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

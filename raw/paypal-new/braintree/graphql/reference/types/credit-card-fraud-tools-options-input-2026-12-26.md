<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/credit-card-fraud-tools-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreditCardFraudToolsOptionsInput

Input · GraphQL API

Input fields that allow you to skip certain fraud checks. These will override Control Panel settings.

## Fields

- `skipCvv` (`Boolean`): Skip CVV checks. Will result in a `cvvResponse` of `BYPASS` in the response from the processor. This only applies to chargeCreditCard and authorizeCreditCard; you cannot use these fields for vaultCreditCard and verifyCreditCard.
- `skipAvs` (`Boolean`): Skip AVS checks. Will result in an `avsPostalCodeResponse` of `BYPASS` in the response from the processor. This only applies to chargeCreditCard and authorizeCreditCard; you cannot use these fields for vaultCreditCard and verifyCreditCard.
- `skipAdvancedFraudChecking` (`Boolean`): Skip [advanced fraud checks](https://developer.paypal.com/braintree/docs/guides/premium-fraud-management-tools/overview/).

## Used by

- [CreditCardTransactionOptionsInput](/braintree/graphql/reference/types/credit-card-transaction-options-input) — Input; fraudTools
- [CreditCardVerificationOptionsInput](/braintree/graphql/reference/types/credit-card-verification-options-input) — Input; fraudTools
- [VaultCreditCardVerificationOptionsInput](/braintree/graphql/reference/types/vault-credit-card-verification-options-input) — Input; fraudTools

## GraphQL definition

```graphql
input CreditCardFraudToolsOptionsInput {
  skipCvv: Boolean
  skipAvs: Boolean
  skipAdvancedFraudChecking: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/credit-card-verification-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreditCardVerificationOptionsInput

Input · GraphQL API

Input fields that specify options for verifying the credit card.

## Fields

- `merchantAccountId` (`ID`) — deprecated since 2025-10-28: ID of the merchant account to use when verifying the credit card.
- `accountType` (`CardAccountType`): The type of account to be used when verifying a combo card.
- `riskData` (`RiskDataInput`): Customer device information, which is sent directly to supported processors for fraud analysis.
- `fraudTools` (`CreditCardFraudToolsOptionsInput`): Control which fraud tools will be applied to this verification. Fraud tools cannot be retroactively applied to a verification if skipped.
- `tokenizedCvv` (`ID`): The CVV for the credit card to be used when verifying the credit card, securely tokenized with the `tokenizeCvv` mutation.
- `amount` (`Amount`): The amount to use to verify the credit card.
- `skip` (`Boolean`): Whether to opt out of verifying the credit card. Defaults to `false`. Clients should only pass `true` in the uncommon scenario that the credit card has been verified externally to Braintree.

## Used by

- [UpdateCreditCardBillingAddressInput](/braintree/graphql/reference/types/update-credit-card-billing-address-input) — Input; verification
- [UpdateCreditCardCardholderNameInput](/braintree/graphql/reference/types/update-credit-card-cardholder-name-input) — Input; verification
- [UpdateCreditCardExpirationDateInput](/braintree/graphql/reference/types/update-credit-card-expiration-date-input) — Input; verification
- [VerifyCreditCardInput](/braintree/graphql/reference/types/verify-credit-card-input) — Input; options

## GraphQL definition

```graphql
input CreditCardVerificationOptionsInput {
  merchantAccountId: ID @deprecated(reason: "Please use `merchantAccountId` in the base input instead.")
  accountType: CardAccountType
  riskData: RiskDataInput
  fraudTools: CreditCardFraudToolsOptionsInput
  tokenizedCvv: ID
  amount: Amount
  skip: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

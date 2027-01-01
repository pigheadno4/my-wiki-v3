<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-pay-pal-billing-agreement-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizePayPalBillingAgreementInput

Input · GraphQL API

Top-level input fields for tokenizing a PayPal account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `merchantAccountId` (`ID`): Braintree merchant account ID associated with the PayPal account to be used for the One-Time payment tokenization.
- `billingAgreement` (`PayPalBillingAgreementInput!`) — required: Input fields for a PayPal Billing Agreement.

## Used by

- [tokenizePayPalBillingAgreement](/braintree/graphql/reference/mutations/tokenize-pay-pal-billing-agreement) — Mutation; input

## GraphQL definition

```graphql
input TokenizePayPalBillingAgreementInput {
  clientMutationId: String
  merchantAccountId: ID
  billingAgreement: PayPalBillingAgreementInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

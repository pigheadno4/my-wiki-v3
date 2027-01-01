<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verify-us-bank-account-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerifyUsBankAccountInput

Input · GraphQL API

Top-level input field for retrying a verification on a bank account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: ID of an existing multi-use payment method to be vaulted.
- `merchantAccountId` (`ID`): ID of the merchant account to use when verifying the payment method.
- `verificationMethod` (`UsBankAccountVerificationMethod!`) — required: Type of US bank account verification to perform.
- `verificationAddOns` (`[UsBankAccountVerificationAddOn!]`): Type of US bank account verification add ons.

## Used by

- [verifyUsBankAccount](/braintree/graphql/reference/mutations/verify-us-bank-account) — Mutation; input

## GraphQL definition

```graphql
input VerifyUsBankAccountInput {
  clientMutationId: String
  paymentMethodId: ID!
  merchantAccountId: ID
  verificationMethod: UsBankAccountVerificationMethod!
  verificationAddOns: [UsBankAccountVerificationAddOn!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/vault-us-bank-account-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VaultUsBankAccountInput

Input · GraphQL API

Top-level input field for vaulting a bank account so it can be used multiple times.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: ID of an existing single-use payment method to be vaulted.
- `verificationMerchantAccountId` (`ID`): ID of the merchant account to use when verifying the payment method.
- `customerId` (`ID`): ID of the customer to associate the resulting multi-use payment method with.
- `verificationMethod` (`UsBankAccountVerificationMethod!`) — required: Type of US bank account verification to perform.
- `verificationAddOns` (`[UsBankAccountVerificationAddOn!]`): Type of US bank account verification add ons.
- `makeDefault` (`Boolean`): This option makes the specified payment method the default for the customer.
- `achMandate` (`String`): Language used to prove that you have the customer's explicit permission to debit their bank account.
- `achMandateAcceptedAt` (`Timestamp`): The date and time when the ACH mandate was accepted by the customer.

## Used by

- [vaultUsBankAccount](/braintree/graphql/reference/mutations/vault-us-bank-account) — Mutation; input

## GraphQL definition

```graphql
input VaultUsBankAccountInput {
  clientMutationId: String
  paymentMethodId: ID!
  verificationMerchantAccountId: ID
  customerId: ID
  verificationMethod: UsBankAccountVerificationMethod!
  verificationAddOns: [UsBankAccountVerificationAddOn!]
  makeDefault: Boolean
  achMandate: String
  achMandateAcceptedAt: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

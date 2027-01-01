<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-transaction-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountTransactionDetails

Object · GraphQL API

Details specific to a US bank account transaction.
Available for PaymentMethodSnapshot when Braintree-Version is 2026-02-18 or later.
For earlier versions, PaymentMethodSnapshot returns UsBankAccountDetails instead.

## Fields

- `usBankAccount` (`UsBankAccountDetails`): The US bank account details.
- `achType` (`ACHType`): The ACH type used for the transaction.
- `requestedAchType` (`ACHType`): The ACH type that was originally requested for the transaction.

## Used by

- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member

## GraphQL definition

```graphql
type UsBankAccountTransactionDetails {
  usBankAccount: UsBankAccountDetails
  achType: ACHType
  requestedAchType: ACHType
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

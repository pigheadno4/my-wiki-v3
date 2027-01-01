<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionPayload

Object · GraphQL API

Top-level output field from creating a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `transaction` (`Transaction`): The transaction representing the charge on the payment method.

## Used by

- [authorizeCreditCard](/braintree/graphql/reference/mutations/authorize-credit-card) — Mutation
- [authorizeInStoreCreditCard](/braintree/graphql/reference/mutations/authorize-in-store-credit-card) — Mutation
- [authorizePaymentMethod](/braintree/graphql/reference/mutations/authorize-payment-method) — Mutation
- [authorizeVenmoAccount](/braintree/graphql/reference/mutations/authorize-venmo-account) — Mutation
- [captureTransaction](/braintree/graphql/reference/mutations/capture-transaction) — Mutation
- [chargeCreditCard](/braintree/graphql/reference/mutations/charge-credit-card) — Mutation
- [chargeInStoreCreditCard](/braintree/graphql/reference/mutations/charge-in-store-credit-card) — Mutation
- [chargePaymentMethod](/braintree/graphql/reference/mutations/charge-payment-method) — Mutation
- [chargeRecurringBillingSubscription](/braintree/graphql/reference/mutations/charge-recurring-billing-subscription) — Mutation
- [chargeUsBankAccount](/braintree/graphql/reference/mutations/charge-us-bank-account) — Mutation
- [chargeVenmoAccount](/braintree/graphql/reference/mutations/charge-venmo-account) — Mutation
- [createOfflineDeclinedTransaction](/braintree/graphql/reference/mutations/create-offline-declined-transaction) — Mutation
- [reverseEmvTransaction](/braintree/graphql/reference/mutations/reverse-emv-transaction) — Mutation
- [sandboxSettleTransaction](/braintree/graphql/reference/mutations/sandbox-settle-transaction) — Mutation
- [updateEmvCaptureData](/braintree/graphql/reference/mutations/update-emv-capture-data) — Mutation
- [updateTransactionAmount](/braintree/graphql/reference/mutations/update-transaction-amount) — Mutation

## GraphQL definition

```graphql
type TransactionPayload {
  clientMutationId: String
  transaction: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

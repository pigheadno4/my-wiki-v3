<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sepa-direct-debit-transaction-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SEPADirectDebitTransactionDetails

Object · GraphQL API

Details about a SEPA Direct Debit account.

## Fields

- `captureId` (`String`): If funds for the transaction have settled, the PayPal ID for the capture of funds.
- `transactionFee` (`MonetaryAmount`): The fee charged by PayPal for the transaction.
- `paymentId` (`String`): PayPal V2 OrderId.

## Used by

- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member

## GraphQL definition

```graphql
type SEPADirectDebitTransactionDetails {
  captureId: String
  transactionFee: MonetaryAmount
  paymentId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

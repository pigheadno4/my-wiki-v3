<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-local-payment-origin-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalLocalPaymentOriginDetails

Object · GraphQL API

Additional information about the local payment method specific to PayPal.

## Fields

- `captureId` (`String`): If funds for the transaction have settled, the PayPal ID for the capture of funds.
- `customField` (`String`): A string of field/value pairs passed directly to PayPal.
- `paymentId` (`String`): The identification value of the payment within PayPal's API.
- `transactionFee` (`MonetaryAmount`): The fee charged by PayPal for the transaction.
- `blikAliases` (`[LocalPaymentBlikAlias!]`): List of BLIK aliases for BLIK OneClick type of local payment.

## Used by

- [PaymentMethodOriginDetails](/braintree/graphql/reference/types/payment-method-origin-details) — Union; Union member

## GraphQL definition

```graphql
type PayPalLocalPaymentOriginDetails {
  captureId: String
  customField: String
  paymentId: String
  transactionFee: MonetaryAmount
  blikAliases: [LocalPaymentBlikAlias!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

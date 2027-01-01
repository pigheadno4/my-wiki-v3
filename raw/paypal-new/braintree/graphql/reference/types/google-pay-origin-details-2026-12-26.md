<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/google-pay-origin-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GooglePayOriginDetails

Object · GraphQL API

Additional information about the payment method specific to Google Pay.

## Fields

- `googleTransactionId` (`String`): A reference ID for the Google transaction.
- `bin` (`String`): The first 6 digits of the credit card, known as the Bank Identification Number. This BIN may differ from the BIN of the customer's actual card.
- `last4` (`String`): The last four digits of the card number. For network tokenized payments, this is the last four digits of the source card(FPAN).For other payment methods, this is the last four digits of the virtual card(DPAN).
- `paymentAccountReference` (`String`): The payment account reference (PAR) value, a non-financial reference number for the card.

## Used by

- [PaymentMethodOriginDetails](/braintree/graphql/reference/types/payment-method-origin-details) — Union; Union member

## GraphQL definition

```graphql
type GooglePayOriginDetails {
  googleTransactionId: String
  bin: String
  last4: String
  paymentAccountReference: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

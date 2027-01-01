<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/apple-pay-origin-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ApplePayOriginDetails

Object · GraphQL API

Additional information about the payment method specific to Apple Pay.

## Fields

- `paymentInstrumentName` (`String`): A human-readable description of the Apple Pay payment method. This usually consists of the Apple Pay card type and its last four digits. If there is no underlying credit card, this will describe the customer's payment method and the parent CreditCardDetail object's last4 field will be null.
- `bin` (`String`): The first 6 digits of the credit card, known as the Bank Identification Number. This BIN may differ from the BIN of the customer's actual card.
- `merchantTokenIdentifier` (`String`): The Merchant Payment Account Number (MPAN), a unique identifier for the customer's card.
- `dpanLastTwo` (`String`): The last two digits of the device primary account number.
- `isDeviceToken` (`Boolean`): Indicates whether this is a device token.
- `last4` (`String`): The last four digits of the card number. For network tokenized payments, this is the last four digits of the source card(FPAN).For other payment methods, this is the last four digits of the virtual card(DPAN).
- `paymentAccountReference` (`String`): The payment account reference (PAR) value, a non-financial reference number for the card.

## Used by

- [PaymentMethodOriginDetails](/braintree/graphql/reference/types/payment-method-origin-details) — Union; Union member

## GraphQL definition

```graphql
type ApplePayOriginDetails {
  paymentInstrumentName: String
  bin: String
  merchantTokenIdentifier: String
  dpanLastTwo: String
  isDeviceToken: Boolean
  last4: String
  paymentAccountReference: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

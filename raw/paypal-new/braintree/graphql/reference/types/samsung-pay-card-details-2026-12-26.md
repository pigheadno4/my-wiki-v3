<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/samsung-pay-card-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SamsungPayCardDetails

Object · GraphQL API

Details about a Samsung Pay card.

Deprecated: Samsung pay is no longer supported.

## Fields

- `brand` (`String`): The display name of the card brand, e.g. "Visa" or "American Express".
- `brandCode` (`CreditCardBrandCode`): A static code identifying the card brand of the FPAN (the customer's actual backing card).
- `bin` (`String`): The first 6 digits of the credit card, known as the Bank Identification Number. This BIN will differ from the BIN of the source (customer's actual) card.
- `binData` (`BinRecord`): Information about the card based on its BIN. This BIN will differ from the BIN of the source (customer's actual) card.
- `sourceCardLast4` (`CreditCardLast4`): The last four digits of the FPAN (the customer's actual backing card).

## Used by

- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member

## GraphQL definition

```graphql
type SamsungPayCardDetails {
  brand: String
  brandCode: CreditCardBrandCode
  bin: String
  binData: BinRecord
  sourceCardLast4: CreditCardLast4
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/bin-record.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BinRecord

Object · GraphQL API

Information about the credit card based on its BIN.

## Fields

- `prepaid` (`BinRecordValue`): Whether or not the card is prepaid, such as a gift card.
- `healthcare` (`BinRecordValue`): Whether the card is designated only to be used for healthcare expenses.
- `debit` (`BinRecordValue`): Whether or not the card is a debit card.
- `durbinRegulated` (`BinRecordValue`): Whether the card is regulated by the Durbin Amendment due to the bank's assets, and therefore has a maximum interchange rate.
- `commercial` (`BinRecordValue`): Whether or not the card is a commercial card and capable of processing Level 2 transactions.
- `payroll` (`BinRecordValue`): Whether or not the card is designated for employee wages.
- `issuingBank` (`String`): The name of the bank that issued the card.
- `countryOfIssuance` (`CountryCode`): The country code of the country that issued the card.
- `productId` (`String`): A code representing any special program from the card issuer the card is part of.
- `prepaidReloadable` (`BinRecordValue`): Whether or not the prepaid card is reloadable.
- `business` (`BinRecordValue`): Whether or not the card is business.
- `consumer` (`BinRecordValue`): Whether or not the card is consumer.
- `corporate` (`BinRecordValue`): Whether or not the card is corporate.
- `purchase` (`BinRecordValue`): Whether or not the card is purchase.

## Used by

- [CreditCardDetails](/braintree/graphql/reference/types/credit-card-details) — Object; binData
- [SamsungPayCardDetails](/braintree/graphql/reference/types/samsung-pay-card-details) — Object; binData

## GraphQL definition

```graphql
type BinRecord {
  prepaid: BinRecordValue
  healthcare: BinRecordValue
  debit: BinRecordValue
  durbinRegulated: BinRecordValue
  commercial: BinRecordValue
  payroll: BinRecordValue
  issuingBank: String
  countryOfIssuance: CountryCode
  productId: String
  prepaidReloadable: BinRecordValue
  business: BinRecordValue
  consumer: BinRecordValue
  corporate: BinRecordValue
  purchase: BinRecordValue
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

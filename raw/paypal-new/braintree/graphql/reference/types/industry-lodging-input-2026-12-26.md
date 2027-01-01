<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/industry-lodging-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IndustryLodgingInput

Input · GraphQL API

Input fields for industry lodging data.

## Fields

- `folioNumber` (`String`): The folio number assigned to the itemized statement assigned to this stay. Alphanumeric with a maximum of 12 characters.
- `checkInDate` (`Date`): Customer check-in date.
- `checkOutDate` (`Date`): Customer check-out date.
- `roomRate` (`Amount`): Hotel daily room charge.
- `roomTax` (`Amount`): Hotel daily tax.
- `noShow` (`Boolean`): Indicates whether or not the customer checked in, rented a car, etc. It should be true when the guest did not show up for the reservation.
- `advancedDeposit` (`Boolean`): This transaction is an advanced payment for a hotel stay.
- `fireSafe` (`Boolean`): This property complies with the Hotel and Motel Fire Safety Act of 1990.
- `propertyPhone` (`String`): The property's 10-digit phone number, consisting of digits (0-9), dashes (-), parentheses (()), and dots (.). Examples: (555)555-1234, 555-555-1234.
- `additionalCharges` (`[IndustryAdditionalChargeInput!]`): The list of additional charges for the hotel stay.

## Used by

- [TransactionIndustryInput](/braintree/graphql/reference/types/transaction-industry-input) — Input; lodging

## GraphQL definition

```graphql
input IndustryLodgingInput {
  folioNumber: String
  checkInDate: Date
  checkOutDate: Date
  roomRate: Amount
  roomTax: Amount
  noShow: Boolean
  advancedDeposit: Boolean
  fireSafe: Boolean
  propertyPhone: String
  additionalCharges: [IndustryAdditionalChargeInput!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/industry-flight-leg-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IndustryFlightLegInput

Input · GraphQL API

Input fields for industry data legs.

## Fields

- `conjunctionTicket` (`String`): The conjunction ticket. Maximum 14 characters.
- `exchangeTicket` (`String`): The ticket number issued when the ticket was exchanged. Maximum 15 characters.
- `couponNumber` (`String`): The coupon number. Exactly 1 character.
- `serviceClass` (`String`): The class of service's IATA code. Maximum 2 characters.
- `carrierCode` (`String`): The carrier's IATA code. Maximum 2 characters.
- `fareBasisCode` (`String`): The fare basis code. Maximum 15 characters.
- `flightNumber` (`String`): The flight number. Maximum 5 characters.
- `departureDate` (`Date`): The day of departure.
- `departureAirportCode` (`String`): The departure airport's IATA code. Exactly 3 characters.
- `departureTime` (`String`): The departure time in the 24-hour format HH:MM.
- `arrivalAirportCode` (`String`): The arrival airport's IATA code. Exactly 3 characters.
- `arrivalTime` (`String`): The arrival time in the 24-hour format HH:MM.
- `stopoverPermitted` (`Boolean`): Indicates whether a stopover is permitted.
- `fareAmount` (`Amount`): The fare amount.
- `feeAmount` (`Amount`): The fee amount.
- `taxAmount` (`Amount`): The tax amount.
- `endorsementOrRestrictions` (`String`): The notes or notations about endorsements or restrictions (e.g. NOT REFUNDABLE).

## Used by

- [IndustryFlightInput](/braintree/graphql/reference/types/industry-flight-input) — Input; legs

## GraphQL definition

```graphql
input IndustryFlightLegInput {
  conjunctionTicket: String
  exchangeTicket: String
  couponNumber: String
  serviceClass: String
  carrierCode: String
  fareBasisCode: String
  flightNumber: String
  departureDate: Date
  departureAirportCode: String
  departureTime: String
  arrivalAirportCode: String
  arrivalTime: String
  stopoverPermitted: Boolean
  fareAmount: Amount
  feeAmount: Amount
  taxAmount: Amount
  endorsementOrRestrictions: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/industry-cruise-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IndustryCruiseInput

Input · GraphQL API

Input fields for industry cruise data.

## Fields

- `travelPackage` (`IndustryCruiseTravelPackageType!`) — required: The cruise travel package.
- `lodgingCheckInDate` (`Date`): The date of cruise check in.
- `lodgingCheckOutDate` (`Date`): The date of cruise check out.
- `departureDate` (`Date`): The date of cruise departure.
- `lodgingName` (`String`): The cruise lodging name.

## Used by

- [TransactionIndustryInput](/braintree/graphql/reference/types/transaction-industry-input) — Input; cruise

## GraphQL definition

```graphql
input IndustryCruiseInput {
  travelPackage: IndustryCruiseTravelPackageType!
  lodgingCheckInDate: Date
  lodgingCheckOutDate: Date
  departureDate: Date
  lodgingName: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-text-value-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTextValueInput

Input · GraphQL API

Input fields for searching text fields or for specific values.

## Fields

- `is` (`String`): Field is exactly this value.
- `isNot` (`String`): Field is not this value.
- `startsWith` (`String`): Field starts with this value.
- `endsWith` (`String`): Field ends with this value.
- `contains` (`String`): Field contains this value.
- `in` (`[String!]`): Field is one of these values.

## Used by

- [InStoreLocationAddressSearchInput](/braintree/graphql/reference/types/in-store-location-address-search-input) — Input; extendedAddress, locality, postalCode, region, streetAddress
- [InStoreLocationConditionInput](/braintree/graphql/reference/types/in-store-location-condition-input) — Input; internalName, name
- [InStoreReaderConditionInput](/braintree/graphql/reference/types/in-store-reader-condition-input) — Input; model, name, serialNumber, softwareVersion
- [MerchantAccountSearchInput](/braintree/graphql/reference/types/merchant-account-search-input) — Input; merchantAccountId
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; planId

## GraphQL definition

```graphql
input SearchTextValueInput {
  is: String
  isNot: String
  startsWith: String
  endsWith: String
  contains: String
  in: [String!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/customer-tax-identifier-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CustomerTaxIdentifierInput

Input · GraphQL API

The customer's tax identifer for a given tax jurisdiction.

## Fields

- `identifier` (`String!`) — required: The identifier provided in the format required for the given tax jurisdiction.
- `countryCode` (`CountryCode!`) — required: The country code of the tax jurisdiction for this tax identifier.

## Used by

- [CustomerInput](/braintree/graphql/reference/types/customer-input) — Input; taxIdentifiers

## GraphQL definition

```graphql
input CustomerTaxIdentifierInput {
  identifier: String!
  countryCode: CountryCode!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

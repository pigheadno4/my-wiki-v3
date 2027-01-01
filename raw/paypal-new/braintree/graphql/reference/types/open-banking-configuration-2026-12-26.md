<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/open-banking-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# OpenBankingConfiguration

Object · GraphQL API

Open Banking Configuration for Bank Account Instant Verification.

## Fields

- `businessNames` (`[String!]`): A list of allowed business names.
- `allowListedDomains` (`[String!]`): A list of allowed Internet domain names (e.g. example.com) allowed for use in return and cancel URLs.
- `profileId` (`String`): The profile ID.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; openBanking

## GraphQL definition

```graphql
type OpenBankingConfiguration {
  businessNames: [String!]
  allowListedDomains: [String!]
  profileId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

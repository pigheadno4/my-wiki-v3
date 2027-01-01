<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-configuration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountConfiguration

Object · GraphQL API

Configuration for US bank account processing.

## Fields

- `routeId` (`String`): The route ID used to process a US bank account payment.
- `plaidPublicKey` (`String`) — deprecated since 2024-02-02: The public key for Plaid to use to log in to a bank account.

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; usBankAccount

## GraphQL definition

```graphql
type UsBankAccountConfiguration {
  routeId: String
  plaidPublicKey: String @deprecated(reason: "US bank logins are no longer supported.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

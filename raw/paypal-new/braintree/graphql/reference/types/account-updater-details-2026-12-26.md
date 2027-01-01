<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/account-updater-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AccountUpdaterDetails

Object · GraphQL API

The result of an account updater evaluation for a transaction.

## Fields

- `status` (`AccountUpdaterStatus`): The account updater outcome reported for the transaction.

## Used by

- [CreditCardTransactionDetails](/braintree/graphql/reference/types/credit-card-transaction-details) — Object; accountUpdaterDetails

## GraphQL definition

```graphql
type AccountUpdaterDetails {
  status: AccountUpdaterStatus
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

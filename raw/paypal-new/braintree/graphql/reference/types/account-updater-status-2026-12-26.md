<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/account-updater-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AccountUpdaterStatus

Enum · GraphQL API

The account updater outcome for a transaction.

## Values

- `CALL_CUSTOMER`: The account updater response requires contacting the customer.
- `CALL_ISSUER`: The account updater response requires contacting the card issuer.
- `CLOSED`: The card account was closed.
- `UPDATED_EXPIRY`: The card expiration date was updated.
- `UPDATED_NUMBER`: The card number was updated.

## Used by

- [AccountUpdaterDetails](/braintree/graphql/reference/types/account-updater-details) — Object; status

## GraphQL definition

```graphql
enum AccountUpdaterStatus {
  CALL_CUSTOMER
  CALL_ISSUER
  CLOSED
  UPDATED_EXPIRY
  UPDATED_NUMBER
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

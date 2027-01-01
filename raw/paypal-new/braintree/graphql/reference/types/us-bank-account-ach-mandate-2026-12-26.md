<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-ach-mandate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountAchMandate

Object · GraphQL API

Details about the customer's acceptance of ACH terms.

## Fields

- `acceptanceText` (`String`) — deprecated since 2025-07-09: The text the customer agreed to when setting up ACH.
- `acceptedAt` (`Timestamp`): Date and time when the text terms were accepted.

## Used by

- [UsBankAccountDetails](/braintree/graphql/reference/types/us-bank-account-details) — Object; achMandate

## GraphQL definition

```graphql
type UsBankAccountAchMandate {
  acceptanceText: String @deprecated(reason: "Acceptance text no longer returned.")
  acceptedAt: Timestamp
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

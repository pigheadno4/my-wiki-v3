<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/merchant-account-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MerchantAccountStatus

Enum · GraphQL API

The status of a merchant account. This determines whether the merchant account can be used to create a Payment, and whether funds can continue to flow to the associated bank account.

## Values

- `ACTIVE`: The merchant account can be used to create transactions and refunds.
- `PENDING`: The merchant account is still being set up, and cannot be used to create transactions or refunds yet.
- `SUSPENDED`: The merchant account cannot be used to process transactions or refunds.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; status

## GraphQL definition

```graphql
enum MerchantAccountStatus {
  ACTIVE
  PENDING
  SUSPENDED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

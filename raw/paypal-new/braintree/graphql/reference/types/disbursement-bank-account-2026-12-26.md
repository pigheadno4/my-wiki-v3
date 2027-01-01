<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/disbursement-bank-account.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisbursementBankAccount

Object · GraphQL API

Details about the disbursement bank account.

## Fields

- `last4` (`String`): The last four digits of the bank account number.
- `routingNumber` (`String`): The routing number of the bank.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; bankAccount

## GraphQL definition

```graphql
type DisbursementBankAccount {
  last4: String
  routingNumber: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

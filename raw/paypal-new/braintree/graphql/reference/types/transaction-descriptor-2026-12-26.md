<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-descriptor.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionDescriptor

Object · GraphQL API

Fields used to define what will appear on a customer's bank statement for a specific purchase.

## Fields

- `name` (`String`): The value in the business name field of a customer's statement.
- `phone` (`String`): The value in the phone number field of a customer's statement.
- `url` (`String`): The value in the URL/web address field of a customer's statement.

## Used by

- [Refund](/braintree/graphql/reference/types/refund) — Object; descriptor
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; descriptor

## GraphQL definition

```graphql
type TransactionDescriptor {
  name: String
  phone: String
  url: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

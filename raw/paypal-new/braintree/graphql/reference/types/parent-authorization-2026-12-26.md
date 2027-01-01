<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/parent-authorization.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ParentAuthorization

Object · GraphQL API

An original authorization's relationship to all its partial capture transactions.

## Fields

- `childCaptures` (`[Transaction!]`): The captures on a partially captured authorization.
- `totalAmountAuthorized` (`MonetaryAmount`): The total amount authorized by this transaction. This amount will not change as this transaction is partially captured.

## Used by

- [PartialCaptureDetails](/braintree/graphql/reference/types/partial-capture-details) — Union; Union member

## GraphQL definition

```graphql
type ParentAuthorization {
  childCaptures: [Transaction!]
  totalAmountAuthorized: MonetaryAmount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

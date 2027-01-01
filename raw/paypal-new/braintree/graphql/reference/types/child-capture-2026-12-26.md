<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/child-capture.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ChildCapture

Object · GraphQL API

A partial capture's relationship to its original authorization transaction.

## Fields

- `parentAuthorization` (`Transaction`): The original authorization whose funds have been partially captured.

## Used by

- [PartialCaptureDetails](/braintree/graphql/reference/types/partial-capture-details) — Union; Union member

## GraphQL definition

```graphql
type ChildCapture {
  parentAuthorization: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

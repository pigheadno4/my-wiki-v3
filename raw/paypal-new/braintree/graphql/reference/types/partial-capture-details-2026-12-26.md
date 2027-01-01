<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/partial-capture-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PartialCaptureDetails

Union · GraphQL API

A union of all possible relationships of transactions involved in partial captures. If the transaction has been partially captured, this links to all its partial capture children; if the transaction represents a partial capture attempt, this links to the original parent authorization.

## Possible types

- `ChildCapture`
- `ParentAuthorization`

## Used by

- [Transaction](/braintree/graphql/reference/types/transaction) — Object; partialCaptureDetails

## GraphQL definition

```graphql
union PartialCaptureDetails = ChildCapture | ParentAuthorization
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

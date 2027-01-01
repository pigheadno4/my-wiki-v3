<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pre-dispute-program.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PreDisputeProgram

Enum · GraphQL API

The pre-dispute program of the dispute.

## Values

- `NONE`: The dispute does not have a pre-dispute program.
- `VISA_RDR`: The dispute is part of the Visa Rapid Dispute Resolution (RDR) program.

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; preDisputeProgram
- [SearchPreDisputeProgramInput](/braintree/graphql/reference/types/search-pre-dispute-program-input) — Input; in, is

## GraphQL definition

```graphql
enum PreDisputeProgram {
  NONE
  VISA_RDR
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

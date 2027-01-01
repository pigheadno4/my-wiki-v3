<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/mandate-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MandateType

Enum · GraphQL API

Mandate type for SEPA Direct Debit Account.

## Values

- `ONE_OFF`
- `RECURRENT`

## Used by

- [SEPADirectDebitAccountDetails](/braintree/graphql/reference/types/sepa-direct-debit-account-details) — Object; mandateType

## GraphQL definition

```graphql
enum MandateType {
  ONE_OFF
  RECURRENT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

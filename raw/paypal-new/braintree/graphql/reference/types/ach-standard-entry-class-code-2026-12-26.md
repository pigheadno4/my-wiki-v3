<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/ach-standard-entry-class-code.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ACHStandardEntryClassCode

Enum · GraphQL API

A NACHA standard entry class (SEC) code, which designates how an ACH transaction was authorized.

## Values

- `CCD`: Corporate credit or debit.
- `PPD`: Prearranged payment and deposit.
- `TEL`: Telephone-initiated.
- `WEB`: Internet-initiated/mobile.

## Used by

- [ChargeUsBankAccountOptionsInput](/braintree/graphql/reference/types/charge-us-bank-account-options-input) — Input; standardEntryClassCode

## GraphQL definition

```graphql
enum ACHStandardEntryClassCode {
  CCD
  PPD
  TEL
  WEB
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

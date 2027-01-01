<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/card-account-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CardAccountType

Enum · GraphQL API

The type of account to be used when transacting with a combo card.

## Values

- `CREDIT`
- `DEBIT`

## Used by

- [CreditCardTransactionDetails](/braintree/graphql/reference/types/credit-card-transaction-details) — Object; accountType
- [CreditCardTransactionOptionsInput](/braintree/graphql/reference/types/credit-card-transaction-options-input) — Input; accountType
- [CreditCardVerificationOptionsInput](/braintree/graphql/reference/types/credit-card-verification-options-input) — Input; accountType
- [VaultCreditCardInput](/braintree/graphql/reference/types/vault-credit-card-input) — Input; accountType

## GraphQL definition

```graphql
enum CardAccountType {
  CREDIT
  DEBIT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

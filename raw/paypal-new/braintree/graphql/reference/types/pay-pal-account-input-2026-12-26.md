<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-account-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalAccountInput

Input · GraphQL API

Input for identifying a PayPal account.

## Fields

- `payerId` (`ID`): The unique PayPal ID of the PayPal account.

## Used by

- [VaultPayPalBillingAgreementInput](/braintree/graphql/reference/types/vault-pay-pal-billing-agreement-input) — Input; indirectPayee

## GraphQL definition

```graphql
input PayPalAccountInput {
  payerId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

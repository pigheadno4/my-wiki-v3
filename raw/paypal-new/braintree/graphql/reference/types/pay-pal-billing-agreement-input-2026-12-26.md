<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-billing-agreement-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalBillingAgreementInput

Input · GraphQL API

Input fields for a PayPal account to be vaulted.

## Fields

- `billingAgreementToken` (`ID!`) — required: The Billing Agreement token.

## Used by

- [TokenizePayPalBillingAgreementInput](/braintree/graphql/reference/types/tokenize-pay-pal-billing-agreement-input) — Input; billingAgreement

## GraphQL definition

```graphql
input PayPalBillingAgreementInput {
  billingAgreementToken: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

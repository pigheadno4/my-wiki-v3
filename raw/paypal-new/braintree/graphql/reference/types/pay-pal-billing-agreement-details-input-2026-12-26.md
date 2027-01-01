<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-billing-agreement-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalBillingAgreementDetailsInput

Input · GraphQL API

Input fields for getting the billing agreement details.

## Fields

- `billingAgreementToken` (`ID!`) — required: The billing agreement token.
- `merchantAccountId` (`ID`): Merchant Account ID.

## Used by

- [paypalBillingAgreementDetails](/braintree/graphql/reference/queries/paypal-billing-agreement-details) — Query; input

## GraphQL definition

```graphql
input PayPalBillingAgreementDetailsInput {
  billingAgreementToken: ID!
  merchantAccountId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

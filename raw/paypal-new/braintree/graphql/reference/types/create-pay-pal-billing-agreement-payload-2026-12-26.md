<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-pay-pal-billing-agreement-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreatePayPalBillingAgreementPayload

Object · GraphQL API

Top-level fields returned from setting up a PayPal Billing Agreement Token.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `billingAgreementToken` (`ID`): The Billing Agreement token.
- `approvalUrl` (`URL`): The URL for getting user approval of the PayPal Billing Agreement.
- `launchPayPalApp` (`Boolean`): Indicates app switch eligibility.

## Used by

- [createPayPalBillingAgreement](/braintree/graphql/reference/mutations/create-pay-pal-billing-agreement) — Mutation

## GraphQL definition

```graphql
type CreatePayPalBillingAgreementPayload {
  clientMutationId: String
  billingAgreementToken: ID
  approvalUrl: URL
  launchPayPalApp: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

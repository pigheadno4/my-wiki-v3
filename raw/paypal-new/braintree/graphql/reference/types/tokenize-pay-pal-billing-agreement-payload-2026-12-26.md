<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-pay-pal-billing-agreement-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizePayPalBillingAgreementPayload

Object · GraphQL API

Top-level fields returned from a tokenized PayPal account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.
- `returnUrl` (`URL`): The URL to which the merchant should redirect the user after tokenizing the PayPal Billing Agreement.

## Used by

- [tokenizePayPalBillingAgreement](/braintree/graphql/reference/mutations/tokenize-pay-pal-billing-agreement) — Mutation

## GraphQL definition

```graphql
type TokenizePayPalBillingAgreementPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
  returnUrl: URL
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

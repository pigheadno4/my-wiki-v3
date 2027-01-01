<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/vault-pay-pal-billing-agreement-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VaultPayPalBillingAgreementPayload

Object · GraphQL API

Top-level fields returned when importing and vaulting a PayPal Billing Agreement.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): The vaulted payment method containing the imported PayPal Billing Agreement.

## Used by

- [vaultPayPalBillingAgreement](/braintree/graphql/reference/mutations/vault-pay-pal-billing-agreement) — Mutation

## GraphQL definition

```graphql
type VaultPayPalBillingAgreementPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

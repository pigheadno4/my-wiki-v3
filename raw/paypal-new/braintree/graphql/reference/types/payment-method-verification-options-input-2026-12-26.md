<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-method-verification-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentMethodVerificationOptionsInput

Input · GraphQL API

Input fields that specify options for verifying the vaulted payment method. Only applicable for payment method types that suport verification.

## Fields

- `merchantAccountId` (`ID`): ID of the merchant account to use when verifying the payment method. The verification will use the default merchant account if this field is left blank.
- `skip` (`Boolean`): Whether to opt out of verifying the payment method. Defaults to `false` for payment methods that support verification. Clients should only pass `true` in the uncommon scenario that the payment method has been verified externally to Braintree.

## Used by

- [RequestVaultFromInStoreReaderInput](/braintree/graphql/reference/types/request-vault-from-in-store-reader-input) — Input; verification
- [VaultPaymentMethodInput](/braintree/graphql/reference/types/vault-payment-method-input) — Input; verification

## GraphQL definition

```graphql
input PaymentMethodVerificationOptionsInput {
  merchantAccountId: ID
  skip: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

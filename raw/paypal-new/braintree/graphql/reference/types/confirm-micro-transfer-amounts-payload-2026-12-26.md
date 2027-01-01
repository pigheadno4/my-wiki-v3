<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/confirm-micro-transfer-amounts-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ConfirmMicroTransferAmountsPayload

Object · GraphQL API

Top-level output field from confirming micro-transfer amounts on bank account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `verification` (`Verification`): The verification that was run on the payment method prior to vaulting.
- `status` (`ConfirmMicroTransferAmountsStatus`): The status of the micro-transfer amounts confirmation.

## Used by

- [confirmMicroTransferAmounts](/braintree/graphql/reference/mutations/confirm-micro-transfer-amounts) — Mutation

## GraphQL definition

```graphql
type ConfirmMicroTransferAmountsPayload {
  clientMutationId: String
  verification: Verification
  status: ConfirmMicroTransferAmountsStatus
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

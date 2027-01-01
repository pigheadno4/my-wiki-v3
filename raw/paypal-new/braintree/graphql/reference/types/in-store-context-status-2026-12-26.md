<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-context-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreContextStatus

Enum · GraphQL API

Potential statuses of a context created as part of an in-store request.

## Values

- `CANCELLED`: The request was canceled.
- `COMPLETE`: The requested operation was successfully completed.
- `FAILED`: The requested operation failed.
- `PENDING`: The request has been sent to the reader and is pending customer or point-of-sale interaction.
- `PROCESSING`: The requested operation is in progress.

## Used by

- [InStoreContext](/braintree/graphql/reference/types/in-store-context) — Object; status
- [InStoreContextPayload](/braintree/graphql/reference/types/in-store-context-payload) — Object; status
- [RequestAmountPromptInStoreContext](/braintree/graphql/reference/types/request-amount-prompt-in-store-context) — Object; status
- [RequestAuthorizeInStoreContext](/braintree/graphql/reference/types/request-authorize-in-store-context) — Object; status
- [RequestChargeInStoreContext](/braintree/graphql/reference/types/request-charge-in-store-context) — Object; status
- [RequestConfirmationPromptInStoreContext](/braintree/graphql/reference/types/request-confirmation-prompt-in-store-context) — Object; status
- [RequestDisplayInStoreContext](/braintree/graphql/reference/types/request-display-in-store-context) — Object; status
- [RequestFirmwareUpdateInStoreContext](/braintree/graphql/reference/types/request-firmware-update-in-store-context) — Object; status
- [RequestMultiChoiceSingleSelectPromptInStoreContext](/braintree/graphql/reference/types/request-multi-choice-single-select-prompt-in-store-context) — Object; status
- [RequestNonPciCardDataInStoreContext](/braintree/graphql/reference/types/request-non-pci-card-data-in-store-context) — Object; status
- [RequestPrintInStoreContext](/braintree/graphql/reference/types/request-print-in-store-context) — Object; status
- [RequestRefundInStoreContext](/braintree/graphql/reference/types/request-refund-in-store-context) — Object; status
- [RequestSignaturePromptInStoreContext](/braintree/graphql/reference/types/request-signature-prompt-in-store-context) — Object; status
- [RequestTextPromptInStoreContext](/braintree/graphql/reference/types/request-text-prompt-in-store-context) — Object; status
- [RequestVaultInStoreContext](/braintree/graphql/reference/types/request-vault-in-store-context) — Object; status

## GraphQL definition

```graphql
enum InStoreContextStatus {
  CANCELLED
  COMPLETE
  FAILED
  PENDING
  PROCESSING
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

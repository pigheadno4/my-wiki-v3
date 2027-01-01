<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-file-evidence-category.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeFileEvidenceCategory

Enum · GraphQL API

For file evidence: the evidence category that specifies which requirement it satisfies.

## Values

- `GENERAL`
- `LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE`
- `MERCHANT_WEBSITE_OR_APP_ACCESS`
- `PROFILE_SETUP_OR_APP_ACCESS`
- `PROOF_OF_3D_SECURE`
- `PROOF_OF_AUTHORIZED_SIGNER`
- `PROOF_OF_DELIVERY`
- `PROOF_OF_DELIVERY_EMP_ADDRESS`
- `PROOF_OF_POSSESSION_OR_USAGE`
- `SIGNED_DELIVERY_FORM`
- `SIGNED_ORDER_FORM`
- `TICKET_PROOF`

## Used by

- [CreateDisputeFileEvidenceInput](/braintree/graphql/reference/types/create-dispute-file-evidence-input) — Input; category

## GraphQL definition

```graphql
enum DisputeFileEvidenceCategory {
  GENERAL
  LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE
  MERCHANT_WEBSITE_OR_APP_ACCESS
  PROFILE_SETUP_OR_APP_ACCESS
  PROOF_OF_3D_SECURE
  PROOF_OF_AUTHORIZED_SIGNER
  PROOF_OF_DELIVERY
  PROOF_OF_DELIVERY_EMP_ADDRESS
  PROOF_OF_POSSESSION_OR_USAGE
  SIGNED_DELIVERY_FORM
  SIGNED_ORDER_FORM
  TICKET_PROOF
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

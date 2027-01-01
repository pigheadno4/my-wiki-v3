<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/non-pci-financial-card-magnetic-stripe-data.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# NonPciFinancialCardMagneticStripeData

Object · GraphQL API

Financial card data from its magnetic stripe, read by an in-store reader.

## Fields

- `track1` (`String`): Track 1 data from the non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card.
- `track2` (`String`): Track 2 data from the non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card.

## Used by

- [NonPciCardData](/braintree/graphql/reference/types/non-pci-card-data) — Union; Union member

## GraphQL definition

```graphql
type NonPciFinancialCardMagneticStripeData {
  track1: String
  track2: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

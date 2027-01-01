<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/non-pci-card-data.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# NonPciCardData

Union · GraphQL API

A union of all possible non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) cards read from an in-store reader.

## Possible types

- `NonPciFinancialCardMagneticStripeData`

## Used by

- [RequestNonPciCardDataInStoreContext](/braintree/graphql/reference/types/request-non-pci-card-data-in-store-context) — Object; cardData

## GraphQL definition

```graphql
union NonPciCardData = NonPciFinancialCardMagneticStripeData
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

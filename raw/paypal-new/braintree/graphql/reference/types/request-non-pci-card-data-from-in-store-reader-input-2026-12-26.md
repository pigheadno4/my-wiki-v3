<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-non-pci-card-data-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestNonPciCardDataFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting non [PCI-scoped](https://www.braintreepayments.com/blog/understanding-pci-dss-compliance) card data from an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request card data from.
- `title` (`String`): Title to be displayed on the in-store reader. 1000 character maximum. '\n' line breaks will be respected.
- `textAreaOne` (`String`): Large text to be displayed on the in-store reader directly below the title. 1000 character maximum. '\n' line breaks will be respected.
- `textAreaTwo` (`String`): Text to be displayed on the in-store reader. 1000 character maximum. '\n' line breaks will be respected.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screen saver is displayed by default.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds. Unsuccessful input attempts will reset the timer.

## Used by

- [requestNonPciCardDataFromInStoreReader](/braintree/graphql/reference/mutations/request-non-pci-card-data-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestNonPciCardDataFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String
  textAreaOne: String
  textAreaTwo: String
  waitForNextRequest: Boolean
  displayTimeout: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

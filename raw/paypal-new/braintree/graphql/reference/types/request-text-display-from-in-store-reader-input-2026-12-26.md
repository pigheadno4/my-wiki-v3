<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-text-display-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestTextDisplayFromInStoreReaderInput

Input · GraphQL API

Input fields for beginning the in-store display text flow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request a text display from.
- `title` (`String`): Title to be displayed on the in-store reader. 1000 character maximum. Only supported on payment application versions >= 5.2.0.
- `alignment` (`InStoreReaderDisplayAlignment`): The way the text is aligned when displayed on an in-store reader. Defaults to CENTER. Only supported on payment application versions >= 5.2.0.
- `text` (`String!`) — required: Text to be displayed on the in-store reader. 65536 character maximum. '\n' line breaks will be respected.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screen saver is displayed by default. Supported on payment application version >= 5.2.0.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds. Only supported on payment application versions >= 5.2.0.

## Used by

- [requestTextDisplayFromInStoreReader](/braintree/graphql/reference/mutations/request-text-display-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestTextDisplayFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String
  alignment: InStoreReaderDisplayAlignment
  text: String!
  waitForNextRequest: Boolean
  displayTimeout: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

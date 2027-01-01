<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-multi-choice-single-select-prompt-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestMultiChoiceSingleSelectPromptFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting a multi-choice single select prompt on an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the in-store reader to request a multi-choice single-select from.
- `title` (`String`): Title to be displayed on the in-store reader. 1000 character maximum.
- `text` (`String`): Text to be displayed on the in-store reader. 65536 character maximum. '\n' line breaks will be respected.
- `alignment` (`InStoreReaderDisplayAlignment`): The way the text is aligned when displayed on an in-store reader. Defaults to CENTER.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screensaver is displayed by default.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds.
- `choices` (`[InStoreChoiceInput!]!`) — required: The list of available choices for user selection, limited to a maximum of 15 choices.

## Used by

- [requestMultiChoiceSingleSelectPromptFromInStoreReader](/braintree/graphql/reference/mutations/request-multi-choice-single-select-prompt-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestMultiChoiceSingleSelectPromptFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String
  text: String
  alignment: InStoreReaderDisplayAlignment
  waitForNextRequest: Boolean
  displayTimeout: Int
  choices: [InStoreChoiceInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-print-text-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStorePrintTextInput

Input · GraphQL API

Input fields for text content to be printed on the in-store reader.

## Fields

- `value` (`String!`) — required: The text value to be printed.
- `endOfLineFlag` (`Boolean`): A boolean flag indicating whether this is the last item on the current line. Defaults to `true`.
- `alignment` (`InStorePrintAlignment`): The alignment of the text on the printed paper. Defaults to `CENTER`.
- `textDecoration` (`InStorePrintTextDecoration`): The decoration of the text. Defaults to `NORMAL`.
- `fontWeight` (`InStorePrintTextFontWeight`): The font weight of the text. Defaults to `NORMAL`.
- `fontStyle` (`InStorePrintTextFontStyle`): The font style of the text. Defaults to `NORMAL`.
- `fontSize` (`Int`): The font size of the text. Defaults to `24`.

## Used by

- [InStorePrintContentInput](/braintree/graphql/reference/types/in-store-print-content-input) — Input; text

## GraphQL definition

```graphql
input InStorePrintTextInput {
  value: String!
  endOfLineFlag: Boolean
  alignment: InStorePrintAlignment
  textDecoration: InStorePrintTextDecoration
  fontWeight: InStorePrintTextFontWeight
  fontStyle: InStorePrintTextFontStyle
  fontSize: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

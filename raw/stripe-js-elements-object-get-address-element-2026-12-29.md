<!-- Source URL: https://docs.stripe.com/js/elements_object/get_address_element -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Get an Address Element

`elements.getElement(type: 'address', options?: object)`

This method retrieves a previously created Address Element.

- `type`
  The type of Element being retrieved, which is `address` in this case.

- `options`
  Options for retrieving the Address Element. You can omit this object when retrieving a single Address Element.
If you provide options, you must specify `mode` to identify which Address Element to retrieve.
    - `mode`
      The mode of the Address Element to retrieve.

### Example

```title
Get an Address Element
```

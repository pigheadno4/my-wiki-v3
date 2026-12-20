<!-- Source URL: https://docs.stripe.com/js/elements_object/update_address_element -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Update an Address Element

`element.update(options: object)`

Updates the options the [Address Element](https://docs.stripe.com/js/element/address_element.md)
was initialized with. Updates are merged into the existing configuration.

- `options`
  Options for updating the Address Element.
    - `fields`
      By default, the Address Element will collect all the necessary information needed for an address.
In some cases, it might be necessary to collect other types of information. You can specify other types of fields to render
in the form with this option.
      - `phone`
        Specify `always` to enable phone number collection in the Address Element.
Only collect phone numbers if you need them for the transaction. Default is `auto`.
    - `validation`
      By default, the Address Element will enforce preset validation for each field.
You can customize the settings by using this option.
      - `phone`
        - `required`
          Specify `always` to make phone number a required field.
The [fields.phone](https://docs.stripe.com/js/elements_object/create_address_element.md#address_element_create-options-fields-phone) option must be set to `always` if this property is specified.
Default is `auto`.

### Example

```title
Update an Address Element
```

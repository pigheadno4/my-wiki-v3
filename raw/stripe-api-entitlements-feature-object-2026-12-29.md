<!-- Source URL: https://docs.stripe.com/api/entitlements/feature/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Feature object

### The Feature object

```json
{
  "id": "feat_test_61QGU1MWyFMSP9YBZ41ClCIKljWvsTgu",
  "object": "entitlements.feature",
  "livemode": false,
  "name": "My super awesome feature",
  "lookup_key": "my-super-awesome-feature",
  "active": true,
  "metadata": {}
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "entitlements.feature")
  String representing the object’s type. Objects of the same type share the same value.

- `active` (boolean)
  Inactive features cannot be attached to new products. The features list endpoint returns them unless you set `archived` to `false`.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `lookup_key` (string)
  A unique key you provide as your own system identifier. This may be up to 80 characters.

- `metadata` (map)
  Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `name` (string)
  The feature’s name, for your own purpose, not meant to be displayable to the customer.

  The maximum length is 80 characters.

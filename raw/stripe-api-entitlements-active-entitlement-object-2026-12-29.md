<!-- Source URL: https://docs.stripe.com/api/entitlements/active-entitlement/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Active Entitlement object

### The Active Entitlement object

```json
{
  "id": "ent_test_61QG5x2cU1GluFTYs41JqiESbLiX8C8O",
  "object": "entitlements.active_entitlement",
  "feature": "feat_test_61QGU1MWyFMSP9YBZ41ClCIKljWvsTgu",
  "lookup_key": "seats-feature",
  "livemode": false
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "entitlements.active_entitlement")
  String representing the object’s type. Objects of the same type share the same value.

- `feature` (string, expandable (can be expanded into an object with the `expand` request parameter))
  The [Feature](https://docs.stripe.com/api/entitlements/feature.md) that the customer is entitled to.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `lookup_key` (string)
  A unique key you provide as your own system identifier. This may be up to 80 characters.

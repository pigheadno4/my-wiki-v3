<!-- Source URL: https://docs.stripe.com/api/product-feature/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The ProductFeature object

### The ProductFeature object

```json
{
  "id": "prodft_BcMBZUWCIOEgEc",
  "object": "product_feature",
  "livemode": false,
  "entitlement_feature": {
    "id": "feat_test_61QGU1MWyFMSP9YBZ41ClCIKljWvsTgu",
    "object": "entitlements.feature",
    "livemode": false,
    "name": "My super awesome feature",
    "lookup_key": "my-super-awesome-feature",
    "metadata": {}
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "product_feature")
  String representing the object’s type. Objects of the same type share the same value.

- [`entitlement_feature`](https://docs.stripe.com/api/product-feature/object.md?query=entitlement_feature) (object)
  The [Feature](https://docs.stripe.com/api/entitlements/feature.md) object attached to this product.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

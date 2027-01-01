<!-- Source URL: https://docs.stripe.com/api/entitlements/feature/updates -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Updates a feature

Update a feature’s metadata or permanently deactivate it.

## Request

```curl
curl https://api.stripe.com/v1/entitlements/features/feat_test_61QGU1MWyFMSP9YBZ41ClCIKljWvsTgu \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "metadata[order_id]=6735"
```

### Response

```json
{
  "id": "feat_test_61QGU1MWyFMSP9YBZ41ClCIKljWvsTgu",
  "object": "entitlements.feature",
  "livemode": false,
  "name": "My super awesome feature",
  "lookup_key": "my-super-awesome-feature",
  "active": true,
  "metadata": {
    "order_id": "6735"
  }
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `active` (boolean, optional)
  Inactive features cannot be attached to new products. The features list endpoint returns them unless you set `archived` to `false`.

- `metadata` (map, optional)
  Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `name` (string, optional)
  The feature’s name, for your own purpose, not meant to be displayable to the customer.

  The maximum length is 80 characters.

## Returns

The updated feature.

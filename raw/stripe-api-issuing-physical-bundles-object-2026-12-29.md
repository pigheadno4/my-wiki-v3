<!-- Source URL: https://docs.stripe.com/api/issuing/physical_bundles/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Physical Bundle object

### The Physical Bundle object

```json
{
  "id": "ics_NLuXJPDYSTjFON",
  "object": "issuing.physical_bundle",
  "livemode": false,
  "name": "US Visa Credit White",
  "features": {
    "card_logo": "required",
    "carrier_text": "optional"
  },
  "status": "active",
  "type": "standard"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "issuing.physical_bundle")
  String representing the object’s type. Objects of the same type share the same value.

- [`features`](https://docs.stripe.com/api/issuing/physical_bundles/object.md?query=features) (object)
  Information about the features available for this physical bundle.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `name` (string)
  Friendly display name.

- `status` (enum)
  Whether this physical bundle can be used to create cards.
Possible enum values:
  - `active`
    Can be used to create cards that fulfill immediately.

  - `inactive`
    Cannot be used to create cards.

  - `review`
    Can be used to create cards but cards will only be fulfilled when this physical bundle is activated.

- `type` (enum)
  Whether this physical bundle is a standard Stripe offering or custom-made for you.
Possible enum values:
  - `custom`
    Available only to you, you manage design and inventory.

  - `standard`
    Publicly available, Stripe manages design and inventory.

<!-- Source URL: https://docs.stripe.com/api/issuing/personalization_designs/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a personalization design

Creates a personalization design object.

## Request

```curl
curl https://api.stripe.com/v1/issuing/personalization_designs \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "name=My personalization design name" \
  -d "preferences[is_default]=false" \
  -d card_logo={{FILE_ID}} \
  -d physical_bundle=ics_Oiw9ahglMfql0U
```

### Response

```json
{
  "id": "ipcd_Oiw9GXcFRE81LZ",
  "object": "issuing.personalization_design",
  "livemode": true,
  "card_logo": "file_1LzR9L2eZvKYlo2CelTpcvKu",
  "carrier_text": null,
  "lookup_key": "my_card_design_lookup_key",
  "metadata": {},
  "name": "My personalization design name",
  "physical_bundle": "ics_Oiw9ahglMfql0U",
  "preferences": {
    "is_default": false
  },
  "rejection_reasons": {
    "card_logo": [],
    "carrier_text": []
  },
  "status": "review"
}
```

## Parameters

- `physical_bundle` (string, required)
  The physical bundle object belonging to this personalization design.

- `card_logo` (string, optional)
  The file for the card logo, for use with physical bundles that support card logos. Must have a `purpose` value of `issuing_logo`.

- [`carrier_text`](https://docs.stripe.com/api/issuing/personalization_designs/create.md?query=carrier_text) (object, optional)
  Hash containing carrier text, for use with physical bundles that support carrier text.

- `lookup_key` (string, optional)
  A lookup key used to retrieve personalization designs dynamically from a static string. This may be up to 200 characters.

  The maximum length is 200 characters.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `name` (string, optional)
  Friendly display name.

  The maximum length is 200 characters.

- [`preferences`](https://docs.stripe.com/api/issuing/personalization_designs/create.md?query=preferences) (object, optional)
  Information on whether this personalization design is used to create cards when one is not specified.

- `transfer_lookup_key` (boolean, optional)
  If set to true, will atomically remove the lookup key from the existing personalization design, and assign it to this personalization design.

## Returns

Returns the created personalization design object.

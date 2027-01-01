<!-- Source URL: https://docs.stripe.com/api/issuing/personalization_designs/reject_testmode -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Reject a personalization design in a sandbox

Updates the `status` of the specified personalization design object in a sandbox to `rejected`.

## Request

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/personalization_designs/ipcd_Oiw9GXcFRE81LZ/reject \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "rejection_reasons[card_logo][]=network_name" \
  -d "rejection_reasons[card_logo][]=inappropriate" \
  -d "rejection_reasons[carrier_text][]=other"
```

### Response

```json
{
  "id": "ipcd_Oiw9GXcFRE81LZ",
  "object": "issuing.personalization_design",
  "livemode": false,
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
    "card_logo": [
      "network_name",
      "inappropriate"
    ],
    "carrier_text": [
      "other"
    ]
  },
  "status": "rejected"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- [`rejection_reasons`](https://docs.stripe.com/api/issuing/personalization_designs/reject_testmode.md?query=rejection_reasons) (object, required)
  The reason(s) the personalization design was rejected.

## Returns

Returns the updated personalization design object.

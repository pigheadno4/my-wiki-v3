<!-- Source URL: https://docs.stripe.com/api/issuing/physical_bundles/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a physical bundle

Retrieves a physical bundle object.

## Request

```curl
curl https://api.stripe.com/v1/issuing/physical_bundles/ics_NLuXJPDYSTjFON \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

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

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the physical bundle object.

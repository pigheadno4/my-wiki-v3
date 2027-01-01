<!-- Source URL: https://docs.stripe.com/api/product-catalog/trial-offer/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a trial offer

Retrieves the trial offer with the given ID.

## Request

```curl
curl https://api.stripe.com/v1/product_catalog/trial_offers/to_1Hh5Xx2eZvKYlo2C8JaUOv4R \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "to_1Hh5Xx2eZvKYlo2C8JaUOv4R",
  "object": "product_catalog.trial_offer",
  "livemode": false,
  "active": true,
  "duration": {
    "relative": {
      "iterations": 2
    },
    "type": "relative"
  },
  "end_behavior": {
    "transition": {
      "price": "price_1Hh5Xx2eZvKYlo2C8JaUOv3P"
    },
    "type": "transition"
  },
  "price": "price_1Hh5Xx2eZvKYlo2C8JaUOv2Q"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the trial offer object.

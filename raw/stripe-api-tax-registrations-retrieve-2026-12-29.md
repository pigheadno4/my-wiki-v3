<!-- Source URL: https://docs.stripe.com/api/tax/registrations/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a registration

Returns a Tax `Registration` object.

## Request

```curl
curl https://api.stripe.com/v1/tax/registrations/{{REGISTRATION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "taxreg_NkyGPRPytKq66j",
  "object": "tax.registration",
  "active_from": 1682036640,
  "country": "US",
  "country_options": {
    "us": {
      "state": "CA",
      "type": "state_sales_tax"
    }
  },
  "created": 1682006400,
  "expires_at": null,
  "livemode": false,
  "status": "active"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

A Tax `Registration` object.

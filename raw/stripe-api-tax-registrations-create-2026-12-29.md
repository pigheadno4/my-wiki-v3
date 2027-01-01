<!-- Source URL: https://docs.stripe.com/api/tax/registrations/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a registration

Creates a new Tax `Registration` object.

#### State sales tax

#### State sales tax

## Request

```curl
curl https://api.stripe.com/v1/tax/registrations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d country=US \
  -d "country_options[us][state]=CA" \
  -d "country_options[us][type]=state_sales_tax" \
  -d active_from=now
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

#### Admissions tax

#### Admissions tax

## Request

```curl
curl https://api.stripe.com/v1/tax/registrations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d country=US \
  -d "country_options[us][state]=CO" \
  -d "country_options[us][type]=admissions_tax" \
  -d "country_options[us][admissions_tax][jurisdiction]=07850" \
  -d active_from=now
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
      "state": "CO",
      "type": "admissions_tax",
      "admissions_tax": {
        "jurisdiction": "07850"
      }
    }
  },
  "created": 1682006400,
  "expires_at": null,
  "livemode": false,
  "status": "active"
}
```

## Parameters

- `active_from` (string, value is "now" | timestamp, required)
  Time at which the Tax Registration becomes active. It can be either `now` to indicate the current time, or a future timestamp measured in seconds since the Unix epoch.

- `country` (string, required)
  Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).

- [`country_options`](https://docs.stripe.com/api/tax/registrations/create.md?query=country_options) (object, required)
  Specific options for a registration in the specified `country`.

- `expires_at` (timestamp, optional)
  If set, the Tax Registration stops being active at this time. If not set, the Tax Registration will be active indefinitely. Timestamp measured in seconds since the Unix epoch.

## Returns

A Tax `Registration` object.

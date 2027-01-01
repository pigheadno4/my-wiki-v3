<!-- Source URL: https://docs.stripe.com/api/tax_rates/update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Update a tax rate

Updates an existing tax rate.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTaxRate
POST /v1/tax_rates {"display_name":"VAT","description":"VAT Germany","percentage":16,"jurisdiction":"DE","inclusive":false}

## Request

```curl
curl https://api.stripe.com/v1/tax_rates/{{TAX_RATE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d active=false
```

### Response

```json
{
  "id": "txr_1MzS4RLkdIwHu7ixwvpZ9c2i",
  "object": "tax_rate",
  "active": false,
  "country": null,
  "created": 1682114687,
  "description": "VAT Germany",
  "display_name": "VAT",
  "effective_percentage": 16,
  "inclusive": false,
  "jurisdiction": "DE",
  "livemode": false,
  "metadata": {},
  "percentage": 16,
  "state": null,
  "tax_type": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `active` (boolean, optional)
  Flag determining whether the tax rate is active or inactive (archived). Inactive tax rates cannot be used with new applications or Checkout Sessions, but will still work for subscriptions and invoices that already have it set.

- `country` (string, optional)
  Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).

- `description` (string, optional)
  An arbitrary string attached to the tax rate for your internal use only. It will not be visible to your customers.

- `display_name` (string, optional)
  The display name of the tax rate, which will be shown to users.

  The maximum length is 50 characters.

- `jurisdiction` (string, optional)
  The jurisdiction for the tax rate. You can use this label field for tax reporting purposes. It also appears on your customer’s invoice.

  The maximum length is 50 characters.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `state` (string, optional)
  [ISO 3166-2 subdivision code](https://en.wikipedia.org/wiki/ISO_3166-2), without country prefix. For example, “NY” for New York, United States.

- `tax_type` (enum, optional)
  The high-level tax type, such as `vat` or `sales_tax`.
Possible enum values:
  - `admissions_tax`
    Admissions Tax

  - `amusement_tax`
    Amusement Tax

  - `attendance_tax`
    Attendance Tax

  - `communications_tax`
    Communications Tax

  - `digital_excise_tax`
    Digital Excise Tax

  - `entertainment_tax`
    Entertainment Tax

  - `get_fund`
    Ghana Education Trust Fund Levy

  - `gross_receipts_tax`
    Gross Receipts Tax

  - `gst`
    Goods and Services Tax

  - `hospitality_tax`
    Hospitality Tax

  - `hst`
    Harmonized Sales Tax

  - `igst`
    Integrated Goods and Services Tax

  - `jct`
    Japanese Consumption Tax

  - `lease_tax`
    Chicago Lease Tax

  - `luxury_tax`
    Luxury Tax

  - `mass_transit_parking_tax`
    Mass Transit Parking Tax

  - `nhil`
    National Health Insurance Levy

  - `parking_tax`
    Parking Tax

  - `pst`
    Provincial Sales Tax

  - `qst`
    Quebec Sales Tax

  - `resort_tax`
    Resort Tax

  - `retail_delivery_fee`
    Retail Delivery Fee

  - `rst`
    Retail Sales Tax

  - `sales_tax`
    Sales Tax

  - `service_tax`
    Service Tax

  - `tourism_tax`
    Tourism Tax

  - `utility_users_tax`
    Utility Users Tax

  - `vat`
    Value-Added Tax

## Returns

The updated tax rate.

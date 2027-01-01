<!-- Source URL: https://docs.stripe.com/api/tax_codes/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# List all tax codes

A list of [all tax codes available](https://docs.stripe.com/tax/tax-categories.md) to add to Products in order to allow specific tax calculations.

#### Default

#### Default

## Request

```curl
curl -G https://api.stripe.com/v1/tax_codes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/tax_codes",
  "has_more": false,
  "data": [
    {
      "id": "txcd_99999999",
      "object": "tax_code",
      "description": "A physical good that can be moved or touched. Also known as tangible personal property.",
      "name": "General - Tangible Goods",
      "requirements": {
        "performance_location": "optional"
      }
    }
  ]
}
```

#### Tax codes with performance location option

#### Tax codes with performance location option

## Request

```curl
curl -G https://api.stripe.com/v1/tax_codes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/tax_codes",
  "has_more": false,
  "data": [
    {
      "id": "txcd_50010001",
      "object": "tax_code",
      "name": "Admission to Amusement, Entertainment & Recreation Venues – Participant",
      "description": "Charges for admission to amusement, recreation, or entertainment venues where the entrant participates in activities, excluding sports activities.",
      "requirements": {
        "performance_location": "required"
      }
    },
    {
      "id": "txcd_50010004",
      "object": "tax_code",
      "name": "Admission to Cinemas (In-Person)",
      "description": "Charges for attending a cinema or movie theater to watch films.",
      "requirements": {
        "performance_location": "required"
      }
    },
    {
      "id": "txcd_20030000",
      "object": "tax_code",
      "name": "General - Services",
      "description": "General category for services. Only use this if you don't have a more specific category. You should set specific tax codes on each product or service you sell. EU only: Business-to-consumer sales are taxable at origin; business-to-business are taxable at destination.",
      "requirements": {
        "performance_location": "optional"
      }
    }
  ]
}
```

## Parameters

- `ending_before` (string, optional)
  A cursor for use in pagination. `ending_before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with `obj_bar`, your subsequent call can include `ending_before=obj_bar` in order to fetch the previous page of the list.

- `limit` (integer, optional)
  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.

- `starting_after` (string, optional)
  A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.

## Returns

A dictionary with a data property that contains an array of up to limit tax codes, starting after tax code starting_after. Each entry in the array is a separate tax code object. If no more tax codes are available, the resulting array will be empty. This request should never return an error.

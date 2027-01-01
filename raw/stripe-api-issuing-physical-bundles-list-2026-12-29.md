<!-- Source URL: https://docs.stripe.com/api/issuing/physical_bundles/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# List all physical bundles

Returns a list of physical bundle objects. The objects are sorted in descending order by creation date, with the most recently created object appearing first.

## Request

```curl
curl -G https://api.stripe.com/v1/issuing/physical_bundles \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/issuing/physical_bundles",
  "has_more": false,
  "data": [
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

- `status` (enum, optional)
  Only return physical bundles with the given status.
Possible enum values:
  - `active`
    Can be used to create cards that fulfill immediately.

  - `inactive`
    Cannot be used to create cards.

  - `review`
    Can be used to create cards but cards will only be fulfilled when this physical bundle is activated.

- `type` (enum, optional)
  Only return physical bundles with the given type.
Possible enum values:
  - `custom`
    Available only to you, you manage design and inventory.

  - `standard`
    Publicly available, Stripe manages design and inventory.

## Returns

A dictionary with a `data` property that contains an array of up to `limit` cards, starting after card `starting_after`. Each entry in the array is a separate physical bundle object. If no more cards are available, the resulting array will be empty.

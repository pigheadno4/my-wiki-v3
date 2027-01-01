<!-- Source URL: https://docs.stripe.com/api/radar/value_list_items/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a value list item

Creates a new `ValueListItem` object, which is added to the specified parent value list.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createRadarValueList
POST /v1/radar/value_lists {"name":"Custom IP Blocklist","alias":"custom_ip_blocklist","item_type":"ip_address"}

## Request

```curl
curl https://api.stripe.com/v1/radar/value_list_items \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d value_list={{VALUE_LIST_ID}} \
  -d "value=1.2.3.4"
```

### Response

```json
{
  "id": "rsli_1MxxosLkdIwHu7ixxvA1yKiZ",
  "object": "radar.value_list_item",
  "created": 1681760074,
  "created_by": "API",
  "livemode": false,
  "value": "1.2.3.4",
  "value_list": "rsl_1MxxosLkdIwHu7ixNiiD01Kj"
}
```

## Parameters

- `value` (string, required)
  The value of the item (whose type must match the type of the parent value list).

  The maximum length is 800 characters.

- `value_list` (string, required)
  The identifier of the value list which the created item will be added to.

## Returns

Returns a `ValueListItem` object if creation succeeds.

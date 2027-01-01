<!-- Source URL: https://docs.stripe.com/api/terminal/readers/delete -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delete a Reader

Deletes a `Reader` object.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTerminalLocation
POST /v1/terminal/locations {"display_name":"My First Store","address":{"line1":"1234 Main Street","city":"San Francisco","postal_code":"94111","state":"CA","country":"US"}}
2. createTerminalReader
POST /v1/terminal/readers {"label":"Blue Rabbit","registration_code":"simulated-wpe","location":"${node.prerequisites.createTerminalLocation.createTerminalLocation:id}"}

## Request

```curl
curl -X DELETE https://api.stripe.com/v1/terminal/readers/{{READER_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "tmr_FDOt2wlRZEdpd7",
  "object": "terminal.reader",
  "deleted": true
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the `Reader` object that was deleted.

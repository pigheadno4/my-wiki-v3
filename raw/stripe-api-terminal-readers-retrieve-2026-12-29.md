<!-- Source URL: https://docs.stripe.com/api/terminal/readers/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Reader

Retrieves a `Reader` object.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTerminalLocation
POST /v1/terminal/locations {"display_name":"My First Store","address":{"line1":"1234 Main Street","city":"San Francisco","postal_code":"94111","state":"CA","country":"US"}}
2. createTerminalReader
POST /v1/terminal/readers {"label":"Blue Rabbit","registration_code":"simulated-wpe","location":"${node.prerequisites.createTerminalLocation.createTerminalLocation:id}"}

## Request

```curl
curl https://api.stripe.com/v1/terminal/readers/{{READER_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "tmr_FDOt2wlRZEdpd7",
  "object": "terminal.reader",
  "action": null,
  "device_sw_version": "2.37.2.0",
  "device_type": "simulated_wisepos_e",
  "ip_address": "0.0.0.0",
  "label": "Blue Rabbit",
  "last_seen_at": 1681320543815,
  "livemode": false,
  "location": "tml_FDOtHwxAAdIJOh",
  "metadata": {},
  "serial_number": "259cd19c-b902-4730-96a1-09183be6e7f7",
  "status": "online"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a `Reader` object if a valid identifier was provided.

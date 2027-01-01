<!-- Source URL: https://docs.stripe.com/api/terminal/readers/cashout_gift_card -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Cashout a Gift Card on a Reader

Initiates a gift card cashout flow on a Reader. A cashout sets the gift card balance to 0.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTerminalLocation
POST /v1/terminal/locations {"display_name":"My First Store","address":{"line1":"1234 Main Street","city":"San Francisco","postal_code":"94111","state":"CA","country":"US"}}
2. createTerminalReader
POST /v1/terminal/readers {"label":"Blue Rabbit","registration_code":"simulated-wpe","location":"${node.prerequisites.createTerminalLocation.createTerminalLocation:id}"}

## Request

```curl
curl https://api.stripe.com/v1/terminal/readers/{{READER_ID}}/cashout_gift_card \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d brand=svs
```

### Response

```json
{
  "id": "tmr_GkoLBwI8ngxx08",
  "object": "terminal.reader",
  "action": {
    "api_error": null,
    "cashout_gift_card": {},
    "failure_code": null,
    "failure_message": null,
    "status": "in_progress",
    "type": "cashout_gift_card"
  },
  "device_sw_version": "",
  "device_type": "simulated_wisepos_e",
  "ip_address": "0.0.0.0",
  "label": "simulated-wpe-e448e0d1-388f-40cd-b30f-ca82de03ced6",
  "last_seen_at": 1783521739952,
  "livemode": false,
  "location": "tml_GczOlAw6Yx2UMe",
  "metadata": {},
  "serial_number": "e448e0d1-388f-40cd-b30f-ca82de03ced6",
  "status": "online"
}
```

## Parameters

- `brand` (enum, required)
  The brand of the gift card.
Possible enum values:
  - `svs`
    SVS gift card.

- `id` (string, required)
  Unique identifier for the object.

- `enable_customer_cancellation` (boolean, optional)
  Enables cancel button on gift card operation screens.

- `on_behalf_of` (string, optional)
  The Stripe account ID to process the gift card operation on behalf of.

## Returns

Returns an updated `Reader` resource.

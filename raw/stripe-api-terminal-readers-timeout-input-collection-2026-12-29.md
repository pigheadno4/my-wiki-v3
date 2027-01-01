<!-- Source URL: https://docs.stripe.com/api/terminal/readers/timeout_input_collection -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Simulate an input collection timeout

Use this endpoint to complete an input collection with a timeout error on a simulated reader.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTerminalLocation
POST /v1/terminal/locations {"display_name":"My First Store","address":{"line1":"1234 Main Street","city":"San Francisco","postal_code":"94111","state":"CA","country":"US"}}
2. createTerminalReader
POST /v1/terminal/readers {"label":"Blue Rabbit","registration_code":"simulated-wpe","location":"${node.prerequisites.createTerminalLocation.createTerminalLocation:id}"}

## Request

```curl
curl -X POST https://api.stripe.com/v1/test_helpers/terminal/readers/{{READER_ID}}/timeout_input_collection \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "tmr_FDOt2wlRZEdpd7",
  "object": "terminal.reader",
  "action": {
    "failure_code": "collect_inputs_timeout",
    "failure_message": "collect inputs was timed out",
    "collect_inputs": {
      "inputs": [
        {
          "type": "signature",
          "custom_text": {
            "title": "Signature",
            "description": "Please sign below",
            "submit_button": "Submit",
            "skip_button": "Skip"
          },
          "required": false,
          "signature": {
            "value": null
          }
        },
        {
          "type": "selection",
          "custom_text": {
            "title": "Selection",
            "description": "Please select one"
          },
          "required": true,
          "selection": {
            "choices": [
              {
                "style": "primary",
                "value": "choice_1"
              },
              {
                "style": "secondary",
                "value": "choice_2"
              }
            ],
            "value": null
          }
        },
        {
          "type": "email",
          "custom_text": {
            "title": "Enter your email",
            "description": "We'll send updates on your order and occasional deals",
            "submit_button": "Submit",
            "skip_button": "Skip"
          },
          "required": false,
          "email": {
            "value": null
          }
        }
      ]
    },
    "status": "failed",
    "type": "collect_inputs"
  },
  "device_deploy_group": null,
  "device_sw_version": null,
  "device_type": "bbpos_wisepos_e",
  "ip_address": "192.168.2.2",
  "label": "Blue Rabbit",
  "livemode": false,
  "location": null,
  "metadata": {},
  "serial_number": "123-456-789",
  "status": "online"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns an updated `Reader` resource.

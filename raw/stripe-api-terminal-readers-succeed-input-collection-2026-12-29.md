<!-- Source URL: https://docs.stripe.com/api/terminal/readers/succeed_input_collection -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Simulate a successful input collection

Use this endpoint to trigger a successful input collection on a simulated reader.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTerminalLocation
POST /v1/terminal/locations {"display_name":"My First Store","address":{"line1":"1234 Main Street","city":"San Francisco","postal_code":"94111","state":"CA","country":"US"}}
2. createTerminalReader
POST /v1/terminal/readers {"label":"Blue Rabbit","registration_code":"simulated-wpe","location":"${node.prerequisites.createTerminalLocation.createTerminalLocation:id}"}

## Request

```curl
curl https://api.stripe.com/v1/test_helpers/terminal/readers/{{READER_ID}}/succeed_input_collection \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d skip_non_required_inputs=none
```

### Response

```json
{
  "id": "tmr_FDOt2wlRZEdpd7",
  "object": "terminal.reader",
  "action": {
    "failure_code": null,
    "failure_message": null,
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
            "value": "file_abcd"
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
            "value": "choice_1"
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
            "value": "someone@example.com"
          }
        }
      ]
    },
    "status": "succeeded",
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

- `skip_non_required_inputs` (enum, optional)
  This parameter defines the skip behavior for input collection.
Possible enum values:
  - `all`
  - `none`

## Returns

Returns an updated `Reader` resource.

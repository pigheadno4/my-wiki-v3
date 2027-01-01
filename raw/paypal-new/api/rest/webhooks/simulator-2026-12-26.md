<!-- Source URL: https://developer.paypal.com/api/rest/webhooks/simulator.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Webhooks simulator
---

# Webhooks simulator (/api/rest/webhooks/simulator)



You can use the simulator to post a mock webhook event message to any listener on HTTPS port 443.  Alternatively, the Webhooks Management API can be used to trigger simulated events.

## Using the simulator [#using-the-simulator]

1. Go to the [Webhooks simulator](/dashboard/webhooksSimulator/). Click **Log In**.

2. Enter your webhook listener URL, and select a sample event from the drop-down list.

3. Click **Send Test**. The simulator queues and attempts to send the event to your webhook listener URL.

### Simulator queues the message [#simulator-queues-the-message]

Once the simulator queues the event message, it will reach your webhook listener URL shortly, often within a minute.

> **Info:** **Note:** These simulated events are for demonstration purposes, to validate the functionality of a webhook listener. You can self-verify the signature of simulated webhooks using the webhook ID string: WEBHOOK\_ID. Because they are mock events:
>
> They are not associated with any App, and will not appear in the dashboard event viewer
>
> They cannot be resent, and their details do not correspond to any real event or transaction
>
> They cannot be verified by posting back to the PayPal verify-webhook-signature endpoint

The simulator will show the status and details of the mock message that was sent:

> Your event has been successfully queued at May 15, 2024, 9:42:52

If sent successfully, below will be the body event payload of a mock message that was sent. Example:

```json
{
  "id": "8PT597110X687430LKGECATA",
  "create_time": "2013-06-25T21:41:28Z",
  "resource_type": "authorization",
  "event_version": "1.0",
  "event_type": "PAYMENT.AUTHORIZATION.CREATED",
  "summary": "A payment authorization was created",
  "resource": {
    "id": "2DC87612EK520411B",
    "create_time": "2013-06-25T21:39:15Z",
    "update_time": "2013-06-25T21:39:17Z",
    "state": "authorized",
    "amount": {
      "total": "7.47",
      "currency": "USD",
      "details": {
        "subtotal": "7.47"
      }
    },
    "parent_payment": "PAY-36246664YD343335CKHFA4AY",
    "valid_until": "2013-07-24T21:39:15Z",
    "links": [
      {
        "href": "https://api-m.paypal.com/v1/payments/authorization/2DC87612EK520411B",
        "rel": "self",
        "method": "GET"
      },
      {
        "href": "https://api-m.paypal.com/v1/payments/authorization/2DC87612EK520411B/capture",
        "rel": "capture",
        "method": "POST"
      },
      {
        "href": "https://api-m.paypal.com/v1/payments/authorization/2DC87612EK520411B/void",
        "rel": "void",
        "method": "POST"
      },
      {
        "href": "https://api-m.paypal.com/v1/payments/payment/PAY-36246664YD343335CKHFA4AY",
        "rel": "parent_payment",
        "method": "GET"
      }
    ]
  },
  "links": [
    {
      "href": "https://api-m.paypal.com/v1/notifications/webhooks-events/8PT597110X687430LKGECATA",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.paypal.com/v1/notifications/webhooks-events/8PT597110X687430LKGECATA/resend",
      "rel": "resend",
      "method": "POST"
    }
  ]
}
```

### Simulator fails to deliver the message [#simulator-fails-to-deliver-the-message]

If the simulator fails to connect to the listener and deliver the message, the event status is updated with error details. See [Troubleshooting delivery problems](/api/rest/webhooks/rest/#troubleshooting-delivery-problems) in the integration guide for information on why deliveries might be failing.

## See also [#see-also]

* [Webhooks overview](/api/rest/webhooks/)
* [Integrate webhooks](/api/rest/webhooks/rest/)
* [Webhooks API reference](/api/webhooks/v1/)

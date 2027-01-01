<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/handle-disputes.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Handle disputes
badges:
  - type: neutral
    text: LIMITED
---

# Handle disputes (/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/handle-disputes)



Buyers can open disputes with Klarna or directly with their payment processor. Klarna or the payment processor makes decisions on these disputes. Timelines for your response to a dispute and the response requirements are governed by Klarna.

**\[Recommended]** Work directly with your buyer to mutually resolve disputes before submitting formal evidence.

## Dispute response requirements [#dispute-response-requirements]

| Dispute type           | Definition                                                              | Response timeline | Required evidence                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ---------------------- | ----------------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Unauthorized**       | Claims that the buyer did not authorize the                 transaction | 5 calendar days   | \*\*Proof of Delivery<br /><br />\*\*Include the following information:<br />                 Physical items: Provide the tracking number, shipping carrier, full delivery address, and the last three digits of the phone number to notify the user about the delivery.Intangibles (such as services, tickets, and travel): Provide compelling evidence to verify the transfer of goods or the completion of the service. This includes a system of record showing the date (YYYY-MM-DD) the item was sent and that it was either:                         Electronically sent to the recipient, including the recipient's address (email, IP, etc.), where applicable; orReceived or accessed by the recipient.Refer to the Merchant Protection Program on Klarna for additional details.<br /> |
| **All other disputes** | Item not received, significantly not as described, and so on.           | 10 calendar days  | Standard PayPal response requirements                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

> **Note:** **Important**: Failure to respond within the required timeframe results in automatic fund reversal.

## Dispute management [#dispute-management]

Respond to and monitor disputes through:

* **PayPal resolution center** - Dashboard interface to submit evidence and track dispute status
* **Disputes APIs** - Programmatic dispute management and status monitoring through API endpoints

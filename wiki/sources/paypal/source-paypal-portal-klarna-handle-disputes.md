---
title: "PayPal · Klarna · Respond to disputes"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/handle-disputes"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/handle-disputes-2027-01-01.md"
tags: [paypal, apm, klarna, disputes, evidence]
---

## Overview

For this limited-release method, buyers may open a case with Klarna or their payment processor. That party decides the claim. Klarna sets the response timetable and requirements (line 16).

## Key takeaways

- The guide recommends working directly with the buyer first. Track the deadline because failure to respond in time leads to automatic reversal of funds (lines 18 and 27).
- Merchants can send evidence and monitor the case through the PayPal Resolution Center or the Disputes APIs (lines 29–34).

## Details

| Claim | Calendar days to respond | Evidence from the table on lines 24–25 |
| --- | ---: | --- |
| Unauthorized physical purchase | 5 | Delivery tracking number, carrier, full delivery address and last three digits of the phone number used for delivery notification. |
| Unauthorized intangible purchase | 5 | Dated system record of transfer or service completion. Document electronic delivery with recipient address where applicable, or receipt or access by the recipient. |
| Other claims, including nonreceipt and significant differences from the description | 10 | Standard PayPal response requirements. |

These are merchant response deadlines for Klarna. The table gives no general buyer filing window.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/handle-disputes-2027-01-01|Klarna · Respond to disputes · January 1, 2027]] — PayPal Developer, limited release

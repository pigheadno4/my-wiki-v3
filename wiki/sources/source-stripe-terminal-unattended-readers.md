---
title: "Stripe — Terminal unattended readers"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/unattended-readers"
raw_files:
  - "stripe-terminal-unattended-readers-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide described self-service card payments on the Verifone UX700 when no business representative supervised the transaction. It covered regional previews, supported card networks, compliance duties and configuration through Terminal Locations (L9–L44, L46–L74).

## Key takeaways and detail locators

- The guide listed unattended UX700 payments as generally available in the US and in public preview in Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, Norway, Poland, Portugal, Spain, Sweden and Switzerland (L9–L27).
- Private preview covered France, Ireland, the United Kingdom and Australia. The guide directed businesses to [contact Sales](https://stripe.com/contact/sales) to join a preview. Neither unattended preview list included New Zealand, leaving eligibility there unresolved (L11–L36).
- Only the Verifone UX700 and the Visa, Mastercard, American Express and Discover networks supported unattended payments in this guide (L42–L43).
- Businesses had to comply with applicable laws and card network rules, provide mandatory disclosures and signage before transaction completion, and provide a physical or digital receipt as required. Noncompliance could lead to fines, chargebacks and other penalties (L44).
- A new `Location` defaulted to `attended`. Marking it `unattended` set all registered readers to that state and caused them to download the necessary configuration (L48).
- Each reader required a setting classification. On-premise meant an employee-managed site with some staff present. Off-premise meant a remotely managed, fully self-service site. The creation example used `attended_type=unattended` and `unattended[premise_type]=off_premise` (L50–L65).
- A Location’s attendance state could not change after creation. Switching states required creating a new Location and deleting the unwanted one. Moving a reader required unregistering it from the original Location and registering it again at the new one. Separate Locations could support both states at the same physical address (L68).
- The guide directed readers to [Connect a reader](https://docs.stripe.com/terminal/payments/connect-reader.md?terminal-sdk-platform=android&reader-type=internet#register-reader) for registration. The link selected Android and internet readers, while the guide described Verifone compatibility with all generally available Terminal integrations. After registration, unattended collection required no PaymentIntent changes (L72–L74).

> [!warning] Contradiction
> The earlier Terminal hardware table listed the UX700 in US public preview and limited private preview to the UK and Ireland. The November unattended payments guide listed US general availability and broader public and private previews (L9–L36).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-unattended-readers-2026-11-07|terminal/unattended-readers · 2026-11-07]]

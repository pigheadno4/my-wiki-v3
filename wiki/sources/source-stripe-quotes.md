---
title: "Stripe — How quotes work"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/quotes"
raw_files:
  - "stripe-quotes-2026-11-07.md"
tags: [stripe, billing-quotes]
---

## Overview

The November 7, 2026 guide described how to offer price estimates combining recurring and one-off items, discounts and taxes. It covered the quote lifecycle, Dashboard and API actions, billing outcomes after acceptance and PDF downloads.

## Key takeaways and detail locators

- For sending and accepting quotes for one-time invoices, the guide instructed users to sign up for Invoicing Plus through the Dashboard. (L13–16)
- Quotes started as editable drafts. Finalization moved a quote to `open`, when only its expiration date could be edited. The assigned number combined `QT`, the customer’s invoice prefix, the quote sequence and a separate revision sequence. (L35–53)
- After customer agreement, users could mark an open quote as accepted through the Dashboard conversion actions or the API. The guide identified the `quote.finalized`, `quote.accepted` and `quote.canceled` webhooks for the corresponding API transitions. (L62–65, L69–91, L114)
- With recurring prices, acceptance created a subscription schedule if the effective date was in the future and a subscription otherwise. The first subscription invoice was a draft with `auto_advance` set to `true`. Without recurring prices, acceptance created an editable draft invoice with `auto_advance` set to `false`. (L69–72)
- Draft and open quotes could be canceled manually or would cancel automatically at expiration. Canceled quotes could no longer be accepted. (L93–114)
- The PDF download example used `files.stripe.com/v1/quotes/{{QUOTE_ID}}/pdf`. The response was a byte stream that could be processed in chunks before the download finished, rather than a JSON response. (L118–125)

> [!warning] Contradiction
> The no-code guide’s subscription instructions described finalization as acceptance. This guide distinguished finalization, which left the quote open for customer action, from acceptance after customer agreement. (L37–39, L64, L69)

## Related

- [[stripe]]
- [[stripe-billing-quotes]]

## Raw Sources

- [[raw/stripe-quotes-2026-11-07|quotes · 2026-11-07]]

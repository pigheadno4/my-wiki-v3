---
title: "Stripe — How quotes work"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/quotes"
raw_files:
  - "stripe-quotes-2026-12-29.md"
  - "stripe-quotes-2026-11-07.md"
tags: [stripe, billing-quotes]
---

## December 29, 2026 · How quotes work

Use Stripe’s Dashboard or API to offer a price estimate combining recurring and one-off items, discounts and taxes. Acceptance generates an invoice, subscription or subscription schedule. Quotes can’t create or update contracts, so create a negotiated contract separately through the Contracts API or Dashboard after customer acceptance.

- Finalization assigns a quote number and moves the editable `draft` to `open`, awaiting customer action. Edits then include only limited fields such as expiration, metadata, collection method and some invoice settings. Draft and open quotes can be canceled. Expired or canceled quotes can’t be accepted.
- With recurring prices, a future effective date produces a subscription schedule, otherwise a subscription. The first subscription invoice is a draft with `auto_advance` set to `true`. Without recurring prices, Stripe creates an editable draft invoice with `auto_advance` set to `false`.

> [!warning] Contradiction
> The earlier no-code subscription instructions described finalization as acceptance. The December 29 guide distinguishes finalization into `open` from customer acceptance into `accepted` (L29–30, L35).

November 7, 2026 instructed readers to sign up for Invoicing Plus for one-time invoice quotes and limited open quote edits to expiration (L13–18, L37). December 29, 2026 omits that signup instruction, explicitly separates contracts from quotes and lists additional editable fields (L9–11, L29). The omission doesn’t establish a change in eligibility. Detailed action, webhook and PDF instructions give way to navigation links (November 7 L55–65, L74–125, December 29 L28–29, L51–56). Numbering and acceptance outcomes remain the same (November 7 L46–53, L69–72, December 29 L35–42, L46–49).

Evidence — [[raw/stripe-quotes-2026-12-29|How quotes work, December 29]] · L9–11 for creation and contracts, L28–31 for status and edit limits, L35–42 for numbering, L46–49 for billing outcomes, L51–56 for management links.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-quotes-2026-12-29|December 29, 2026 · How quotes work]]

- [[raw/stripe-quotes-2026-11-07|quotes · 2026-11-07]]

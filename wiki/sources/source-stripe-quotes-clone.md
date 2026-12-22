---
title: "Stripe — Renegotiate a quote"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/quotes/clone"
raw_files:
  - "stripe-quotes-clone-2026-11-07.md"
tags: [stripe, billing-quotes]
---

## Overview

The November 7, 2026 guide described how to renegotiate quotes through the Dashboard or API by creating a linked revision of an open quote or an independent duplicate of a draft, open, or accepted quote.

## Key takeaways and detail locators

- The guide allowed sandbox use. Finalizing, downloading, or accepting quotes for one-time invoices in live mode through the API or Dashboard required an upgrade to Invoicing Plus. (L9)
- Duplicating a finalized quote copied its details into an editable draft that could be finalized and sent to the customer. For an open quote, the Dashboard offered **Revise quote** in the quote details overflow menu. (L11–23)
- A revision began as a `draft`. Finalization appended the revision number to the existing quote number and automatically canceled any related `open` quote. Only one quote in the revision family could be `open` at a time. Accepting a revision canceled all other revisions of that quote. (L36)
- The Dashboard offered **Duplicate quote** from the quote details or Quotes page overflow menu. An independent duplicate retained no relationship to the original, so editing or finalizing it left the original unaffected. (L40–54)
- The revision instructions linked to Quote Update and named `revision=true`, while the curl example posted to `/v1/quotes` with `from_quote[quote]` and `from_quote[is_revision]=true` in the request body. The independent duplication instructions referred once to duplicating an invoice, but the surrounding text described a quote and the example posted only `from_quote[quote]` to `/v1/quotes`. (L15, L27–33, L54–59)

## Related

- [[stripe]]
- [[stripe-billing-quotes]]

## Raw Sources

- [[raw/stripe-quotes-clone-2026-11-07|quotes/clone · 2026-11-07]]

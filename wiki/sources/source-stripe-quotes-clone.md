---
title: "Stripe — Renegotiate a quote"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/quotes/clone"
raw_files:
  - "stripe-quotes-clone-2026-12-29.md"
  - "stripe-quotes-clone-2026-11-07.md"
tags: [stripe, billing-quotes]
---

## December 29, 2026 · Renegotiate a quote

Renegotiate a finalized Stripe quote by copying its details into an editable draft. Revise an open quote to keep it linked to the original, or independently duplicate a draft, open or accepted quote without affecting the original.

- In the Dashboard, select **Revise quote** or **Duplicate quote**. The API examples create a quote with `from_quote[quote]` and add `from_quote[is_revision]=true` for a revision. Finalizing a revision appends its revision number to the original number and automatically cancels any related open quote. Only one quote in the revision family can be open at a time. Accepting a revision cancels all other revisions.
- Sandbox testing is available. Finalizing, downloading or accepting live-mode quotes for one-time invoices through the API or Dashboard requires Invoicing Plus. Stripe Billing includes live-mode subscription quotes.

> [!warning] Contradiction
> The duplication instructions say “duplicate an invoice” once, but the surrounding text describes an independent quote and the example posts to `/v1/quotes` (L54–59).

November 7, 2026 linked revisions to Quote Update and named `revision=true`, although its example already created a quote with `from_quote[is_revision]=true` (L15, L27–33). December 29, 2026 explicitly documents Quote Create and `from_quote.is_revision=true`, matching the unchanged example (L15, L27–33). December also specifies Stripe Billing coverage for live-mode subscription quotes while retaining the one-time invoice requirement (November L9, December L11). Revision cancellation and independent duplication remain unchanged (both L36–59).

Evidence — [[raw/stripe-quotes-clone-2026-12-29|Renegotiate a quote, December 29]] · L9–11 for draft creation and plan requirements, L13–36 for revisions and cancellation, L38–60 for independent duplication.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-quotes-clone-2026-12-29|December 29, 2026 · Renegotiate a quote]]

- [[raw/stripe-quotes-clone-2026-11-07|quotes/clone · 2026-11-07]]

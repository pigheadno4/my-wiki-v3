---
title: "Stripe — Build a Custom Capital Program"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/api-integration"
raw_files:
  - "stripe-capital-api-integration-2026-11-07.md"
tags: [stripe, capital, connect, financing, webhooks]
---

## Platform program and offer delivery

The November 7, 2026 [[stripe|Stripe]] guide describes a custom [[stripe-capital|Capital]] integration for Connect platforms. Platforms can market offers through email, embedded presentation, or both. The guide requires reporting access while financing is active and after full repayment. Confirm Connect branding, create test offers in a sandbox, and list platform offers or retrieve one by ID (raw lines 9–80).

Stripe manages offers on the platform account. Configure Capital events on the **platform account's** webhook endpoint without the `connect` parameter. For platforms sending their own offer emails, on `capital.financing_offer.created` the guide says to send the offer email immediately, BCC `capital-offers@stripe.com`, and submit user-facing material changes for Stripe's approval. After sending, mark the offer delivered (raw lines 82–94 and 136–173).

> [!warning] Mark Delivered request method
> The guide's curl omits a method and request data (raw lines 136–147). The separate [[source-stripe-api-capital-financing-offers-mark-delivered|Mark Delivered API]] shows `POST /v1/capital/financing_offers/{id}/mark_delivered` and requires the offer ID ([operation request, raw lines 9–14](../../raw/stripe-api-capital-financing-offers-mark-delivered-2026-11-07.md#L9-L14), [required ID and result, raw lines 41–48](../../raw/stripe-api-capital-financing-offers-mark-delivered-2026-11-07.md#L41-L48)).

## Hosted links and application review

For custom offer emails, send a stable platform URL which authenticates the connected account, generates a fresh short-lived `capital_financing_offer` Account Link and redirects to it. The request illustration includes refresh and return URLs. Directly emailing the generated link risks expiry before opening (raw lines 92–134).

Delivering the offer indicates it was sent or shown. For a Financing Offer, `accepted` means application submitted and pending review. `paid_out` identifies disbursement, and `fully_repaid` indicates the principal and applicable fee have been paid. Expiration, rejection, cancellation, replacement and acceptance of another offer have separate events. The guide excludes `capital.financing_offer.canceled` from sandbox webhook simulation (raw lines 149–183 and 290–314). See [[source-stripe-capital-replacements#Sandbox replacement and terminal states]] for the sandbox replacement sequence, replacement IDs, and the distinct original-offer terminal states.

Provide the review tracker through the Capital Financing embedded component or a `capital_financing_reporting` Account Link. Stripe may contact the connected account directly for additional information. Requirements limited to `loans` or `cash_advances` do not affect other capabilities. The associated `account.updated` is informational and contains the complete account requirements state. For Capital-specific handling, inspect the relevant capability's requirements (raw lines 185–224).

## Servicing, reporting and live activation

The sandbox workflow simulates approval, reporting access, manual payment and full repayment. The test reporting page can take up to 15 minutes to enable **Make payment**. Retrieve the Financing Summary with `Stripe-Account` set to the connected account ID. The separate Financing Summary object uses `accepted` for active financing already paid out ([Summary raw lines 41–51](../../raw/stripe-api-capital-financing-summary-object-2026-11-07.md#L41-L51)). Keep the reporting page available for past financing details (raw lines 226–288).

When enabled in live mode, automatic offers are created daily. The guide says eligible connected accounts need an email saved with Stripe for transactional email and directs platforms to contact Stripe for live Financing Offers API access. Confirm addresses in Comms Center if using Stripe co-branded no-code emails. Sandbox fixtures establish no live funding outcome (raw lines 316–327).

- [[source-stripe-api-capital-financing-summary-object#January 2026 preview Capital line-of-credit events]] — 2026-01-28.preview reference. Dated Capital line-of-credit event and financing summary scope.

## Related Pages

- [[stripe-capital#Integration modes]] — Capital integration routes.
- [[source-stripe-capital-how-capital-for-platforms-works]] — platform program overview.
- [[source-stripe-api-capital-connect-financing-object]] — separate offer object and statuses.
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — delivery acknowledgment operation.
- [[source-stripe-api-capital-financing-summary-object]] — connected-account financing summary.

## Raw Sources

- [[raw/stripe-capital-api-integration-2026-11-07|Stripe — Build a Custom Capital Program, captured November 7, 2026]]

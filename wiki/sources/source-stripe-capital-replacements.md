---
title: "Stripe — Capital Financing Offer Replacements"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/replacements"
raw_files:
  - "stripe-capital-replacements-2026-12-29.md"
  - "stripe-capital-replacements-2026-11-07.md"
tags: [stripe, capital, connect, financing, webhooks]
---

## December 29, 2026 · Replacements

Stripe’s December 29, 2026 guide limits Capital financing offer replacements to the US. Handle `capital.financing_offer.replacement_created` and update the connected account’s active offer ID if your platform stores it. The replacement becomes the current offer with status `delivered`.

The guide assumes a completed API integration. Replacements are disabled by default. After adding support, submit integration and API-use details to Stripe for compliance review through the Change Request Form.

- For a `pre_submission_upgrade`, the connected account links third-party data and receives improved terms before applying. Test with a `delivered` sandbox offer. The original ends as `replaced`.
- For a `post_submission_counteroffer`, Stripe declines the application and offers different terms. Test with an `accepted` sandbox offer. The original ends as `rejected`.

The sandbox Dashboard shows **Replace offer** only for never-replaced offers in `undelivered`, `delivered` or `accepted` status. The webhook example identifies the original through `replacement_for`. Retrieve the original to check its `replacement` reference.

The November 7, 2026 guide introduced the replacement scenarios without a market restriction (lines 5–18). The December 29, 2026 guide explicitly limits replacements to the US (lines 5–18). Both give the same compliance, sandbox, webhook and original-offer status instructions (November 7 lines 33–103, December 29 lines 27–97). The revised example IDs and webhook definition do not change those instructions.

Evidence — [[raw/stripe-capital-replacements-2026-12-29|Replacements, December 29]] · Availability and replacement types, lines 9–25. Before you begin, lines 27–30. Sandbox setup and replacement controls, lines 32–56. Webhook and active offer ID, lines 58–86. Retrieve the replaced offer, lines 88–97.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Replacement types and access

The November 7, 2026 [[stripe|Stripe]] [[stripe-capital|Capital for platforms]] guide describes new offers replacing outstanding offers. A `pre_submission_upgrade` improves terms before application submission, for example after the connected account supplies third-party data. A `post_submission_counteroffer` follows a declined application and offers different terms. Stripe's examples are illustrative, including whether and how much revised financing is offered (raw lines 9–31).

The guide assumes a Capital API integration. Replacement is disabled by default. Update the integration to support replacement and submit the integration and API-use details for Stripe compliance review (raw lines 33–36).

## Sandbox replacement and terminal states

Create a sandbox offer as `delivered` for a pre-submission upgrade test or `accepted` for a post-submission counteroffer test. The Dashboard action appears only for never-replaced offers in `undelivered`, `delivered`, or `accepted` status (raw lines 38–62).

The `capital.financing_offer.replacement_created` webhook contains the new offer, including `replacement_for` and `replacement_type` in the example. The new offer is `delivered` and becomes the current offer. Update the stored active offer ID if the platform tracks it (raw lines 64–92).

Retrieve the original offer to see its `replacement` reference. Its terminal status is `replaced` for a pre-submission upgrade and `rejected` for a post-submission counteroffer. The replacement's delivered state does not establish acceptance or funding (raw lines 94–103).

## Related Pages

- [[stripe-capital#Offers and account context]] — Capital offers.
- [[source-stripe-api-capital-connect-financing-object]] — original and replacement offer fields.
- [[source-stripe-capital-api-integration]] — platform webhook and application integration.
- [[source-stripe-capital-refills]] — separate follow-on financing path.

## Raw Sources

- [[raw/stripe-capital-replacements-2026-12-29|December 29, 2026 · Replacements]]

- [[raw/stripe-capital-replacements-2026-11-07|Stripe — Capital Financing Offer Replacements, captured November 7, 2026]]

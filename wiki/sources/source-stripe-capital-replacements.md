---
title: "Stripe — Capital Financing Offer Replacements"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/replacements"
raw_files:
  - "stripe-capital-replacements-2026-11-07.md"
tags: [stripe, capital, connect, financing, webhooks]
---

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

- [[raw/stripe-capital-replacements-2026-11-07|Stripe — Capital Financing Offer Replacements, captured November 7, 2026]]

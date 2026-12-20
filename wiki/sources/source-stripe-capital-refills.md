---
title: "Stripe — Capital Refill Financing"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/refills"
raw_files:
  - "stripe-capital-refills-2026-11-07.md"
tags: [stripe, capital, connect, refills, financing, webhooks]
---

## Eligibility and offer lifecycle

The November 7, 2026 [[stripe|Stripe]] [[stripe-capital|Capital for platforms]] guide describes additional offers after substantial progress paying down active financing. Stripe evaluates connected accounts with active financing daily. Use the API integration for the examples. On `capital.financing_offer.created`, `product_type=refill` identifies a refill, and `offered_terms.campaign_type` helps select approved messaging for email, embedded component or in-app notification. Acceptance uses the existing offer Account Link setup and allows selecting an amount up to the qualified maximum (raw lines 7–25).

> [!warning] Contradiction
> The dedicated Refills guide describes substantial progress. The November platform overview uses about 80% repaid and the reporting guide uses around 75%. Neither figure establishes an exact threshold. See [[source-stripe-capital-reporting#Dashboard funnel, eligibility and export]].

A refill may discount the remaining fee on the previous financing. The potential percentage is `offered_terms.previous_financing_fee_discount_rate`. The accepted event includes the selected amounts. Its `previous_financing_fee_discount_amount` is null until the prior financing is fully paid and the discount determined. It remains null if no discount applies. The event example uses `api_version=2022-02-28` (raw lines 27–67).

## Prior balance payoff and stacked refills

For approved US, Australian and Canadian refills, the new financing first pays and closes the remaining balance of the prior financing. The connected account receives the difference. The new payout sends `capital.financing_offer.paid_out`. The guide routes post-payout details to Financing Summary and Financing Reporting (raw lines 9–11 and 69–96).

For UK, French and German connected accounts, the prior financing stays active after the refill is paid out. The new withholding rate applies to the prior financing first, then to the refill when the prior financing is repaid. The prior financing's `capital.financing_offer.fully_repaid` arrives when it is actually repaid, separately from the refill payout. Both routes use the same offer-created event and `product_type=refill` (raw lines 98–114).

## Related Pages

- [[stripe-capital#Financing terms and repayment]] — market and repayment scope.
- [[source-stripe-capital-how-capital-for-platforms-works]] — country-specific products and refill context.
- [[source-stripe-capital-api-integration]] — Account Link and offer notifications.
- [[source-stripe-api-capital-connect-financing-object]] — offer terms and statuses.
- [[source-stripe-api-capital-financing-summary-object]] — separate summary object.

## Raw Sources

- [[raw/stripe-capital-refills-2026-11-07|Stripe — Capital Refill Financing, captured November 7, 2026]]

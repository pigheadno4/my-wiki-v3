---
title: "Stripe — Embedded components 1099 walkthrough for platforms"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-tax-reporting-forms]
canonical_url: "https://docs.stripe.com/connect/platform-embedded-taxes-walkthrough"
raw_files:
  - "stripe-connect-platform-embedded-taxes-walkthrough-2026-12-29.md"
  - "stripe-connect-platform-embedded-taxes-walkthrough-2026-11-07.md"
---

## December 29, 2026 · Embedded components 1099 walkthrough for platforms

When a platform enables Optional Postal Delivery, connected accounts agreeing to paperless 1099 delivery in the embedded account management component can also request a paper copy. The documents component’s consent prompt does not offer that option.

- Platforms integrate and configure Connect embedded components and enable e-delivery. If the platform selects pre-filing confirmation, Stripe emails eligible connected accounts starting the week of November 3 and directs them to account management on the platform’s site or app (lines 9–11, 19–29).
- If the platform has applied 1099 capabilities, updating a name and TIN to a combination that fails to match IRS records can lead Stripe to block the connected account. If Stripe cannot complete KYC from the supplied information, payouts are blocked until the account corrects it (line 38).
- After the platform files in its Stripe Dashboard, Stripe emails the connected account that the form is ready. New forms appear after filing and can be downloaded once the platform makes them available in the documents component. Most accounts must enter the last four digits of the TIN on that form (lines 51–60).

On November 7, 2026, the embedded walkthrough said connected accounts could not request a paper copy alongside e-delivery (line 41). On December 29, 2026, it explicitly allows that request when the platform enables Optional Postal Delivery and the account agrees to paperless delivery in account management. The documents consent prompt excludes the request (line 47). December also clarifies where the pre-filing email leads and directs Express users to a separate walkthrough (lines 9–11, 29). The edit establishes neither a rollout date nor automatic mailing.

Evidence — [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-12-29|Embedded components 1099 walkthrough for platforms, December 29]] · December 29, 2026 lines 9–11, 19–29, 34–47 and 49–60, especially “Agree to paperless delivery” at lines 40–47.

## Related

[[stripe]] · [[stripe-tax-reporting-forms]]

## Raw Sources

- [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-12-29|December 29, 2026 · Embedded components 1099 walkthrough for platforms]]

- [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-11-07|Previous November 7 capture for comparison]]


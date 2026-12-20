---
title: "November 2026 Connect Tax ID Additional Verification"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/connect-tax-id-onboarding"
raw_files:
  - "stripe-connect-connect-tax-id-onboarding-2026-11-07.md"
tags: [stripe, connect, tax-reporting, tax-id, verification, preview]
---

## November 2026 Connect Tax ID Additional Verification

The November 7, 2026 [[stripe|Stripe]] capture describes a US private preview for collecting and verifying connected accounts' tax IDs before issuing 1099s. The platform adds a requirement and collects the connected account's personal or business name and TIN through the route appropriate to its Dashboard access. Stripe compares the details with the IRS database. IRS confirmation satisfies the requirement, and a missing match triggers the platform's selected enforcement limits (raw lines 9–23 and 30–32).

### Enforcement choices

The platform chooses whether to block payouts or payments if the verified TIN is missing, and selects when the restriction applies (raw lines 23–28).

| Mode | When a block applies |
| --- | --- |
| Upfront | Immediately when a verified TIN is missing. |
| Volume | After the specified processing volume in USD. |
| Time | After the specified number of days. |
| Combo | After either the time or the processing volume threshold is met. |

The guide states that filing a 1099 with incorrect information might incur an IRS fine of up to USD 310 per submission. This is the dated guide's statement about possible penalties. Filing thresholds and jurisdiction-specific requirements follow the separate [[stripe-tax-reporting-forms#Related routes|Tax Reporting Forms]] routes. The preview asks users to contact Stripe for access and provides no threshold parameter schema, retry or release timing, or account-specific filing or access outcome (raw lines 9–13 and 21–32).

## Related Pages

- [[source-stripe-connect-additional-verifications#Access and separate workflows]] — Broader supplemental verification and separate access routes.
- [[stripe-tax-reporting-forms#Related routes]] — Form-specific filing and tax reporting guides.

## Raw Sources

- [[raw/stripe-connect-connect-tax-id-onboarding-2026-11-07|Connect Tax ID Additional Verification, captured 2026-11-07]]

---
title: "Stripe — Treasury for platforms"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect"
raw_files:
  - "stripe-treasury-connect-2026-12-29.md"
  - "stripe-treasury-connect-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## December 29, 2026 · Treasury for platforms

Connect platforms can offer eligible connected accounts funds separation and storage, bill pay and cash flow management through Stripe’s banking partnerships. Platforms must contact sales to request access in every supported region and check separate feature requirements.

- The December 29 overview lists AT, BE, BG, CY, DE, EE, ES, FI, FR, GB, GR, HR, IE, IT, LT, LU, LV, MT, NL, PT, SI and SK in public preview and AU, CA and US in private preview (L13–L46).
- Configure connected accounts for the capabilities each feature needs. The integration list marks financial account-backed cards, multi-currency accounts, embedded finance components and marketplace consumer storage and respending as private previews (L66–L76).

On November 7, 2026, only GB was listed in public preview. On December 29, 2026, 21 other markets moved from the private to the public preview list, leaving AU, CA and US in private preview. Both captures directed platforms in every supported region to contact sales. December added an explicit reminder to check feature-specific access and availability (both L13–L46). December also added a private-preview Issuing example under Integrate while retaining the private-preview card guide (November 7 L58–L70, L86 and December 29 L58–L72, L88).

Evidence — [[raw/stripe-treasury-connect-2026-12-29|Treasury for platforms, December 29]] · Availability L11–L46, Integrate L58–L72, Manage your accounts L74–L78 and Move money L80–L88

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 overview described how Connect platforms could offer eligible connected accounts funds separation and storage, bill pay, and cash flow management through Stripe’s banking partnerships (L5–L9).

## Key takeaways and detail locators

- The guide listed GB in public preview (L13–L15) and AT, AU, BE, BG, CA, CY, DE, EE, ES, FI, FR, GR, HR, IE, IT, LT, LU, LV, MT, NL, PT, SI, SK and US in private preview (L17–L42). Platforms had to contact sales to request access in every supported region (L44–L46).
- The overview linked to eligibility and account configuration guidance without specifying eligibility criteria or an integration API version (L9, L48–L54, L72–L76).
- The integration links marked multi-currency financial accounts and currency conversion, embedded finance components, and marketplace consumer fund storage and respending as private previews (L66–L70). The Features list repeated the embedded finance and marketplace links without preview labels (L98–L100). Cards drawing funds from financial accounts were also marked private preview (L86).
- The money movement guides distinguished funding a financial account, transferring funds to another account owned by the same entity, and paying other recipients from a financial account (L78–L84).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-2026-12-29|December 29, 2026 · Treasury for platforms]]

- [[raw/stripe-treasury-connect-2026-11-07|treasury/connect · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-treasury-connect-compliance-2026-11-07|treasury/connect/compliance · 2026-11-07]] — Treasury for platforms marketing compliance by region for the US and the UK and EEA.
  - US `?t4p-geo=us` (uncollected)
  - UK and EEA `?t4p-geo=emea` (uncollected)

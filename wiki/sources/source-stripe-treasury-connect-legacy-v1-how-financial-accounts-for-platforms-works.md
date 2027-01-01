---
title: "Stripe — How Treasury for platforms works (legacy v1)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/how-financial-accounts-for-platforms-works"
raw_files:
  - "stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Connect platforms could offer financial accounts and money movement to eligible connected accounts under legacy Treasury for platforms v1. It warned against building new v1 integrations because v1 lacked many features introduced in v2 (L9–L15).

## Key takeaways and detail locators

- Eligible connected accounts had no Stripe-hosted dashboard. The platform had to collect requirements and bear loss liability. Custom connected accounts were among those supported (L83–L87).
- Platforms were responsible for maintaining a minimum API version, communicating terms of service updates, handling information requests, supporting connected accounts and vetting them for fraud. The guide did not specify the minimum version (L89).
- Platforms onboarded customers through Connect and could create financial accounts for them through the Treasury API (L76–L78, L91–L93).

> [!warning] Contradiction
> The feature list included multiple financial accounts per connected account (L38), while the architecture section specified a one-to-one relationship unless the platform enrolled in the Multi Financial Account preview (L93). The Treasury Financial Accounts API source recorded a January 2025 general-availability announcement for Treasury-enabled accounts. The capture did not resolve which enrollment rule applied.

- Platforms could fund connected accounts’ financial accounts and move money between them. Connected accounts could fund their own financial accounts from external banks. Platforms using Stripe Issuing could link payment cards to those balances (L95).
- The guide listed ACH, wire transfers, incoming Real-Time Payments and instant transfers between financial accounts. It marked same-day ACH and mobile check acceptance as private previews (L41–L51).
- Financial accounts had routing numbers, and balances might qualify for FDIC pass-through deposit insurance (L97). In the US, Stripe Payments Company provided Treasury for platforms as a licensed money transmitter, and Stripe’s FDIC-member bank partners held the funds. Celtic Bank provided card and other credit products, which Stripe, Inc. and Stripe Servicing, Inc. serviced (L106).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works-2026-11-07|treasury/connect/legacy/v1/how-financial-accounts-for-platforms-works · 2026-11-07]]

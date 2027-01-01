---
title: "Adyen peak-season in-person payment preparation"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/peak-season/in-person-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/industries/peak-season/in-person-payments/2026-12-27.md"
  - "adyen/docs/industries/peak-season/in-person-payments/2026-09-15.md"
tags: [adyen, point-of-sale, peak-season, terminals, offline-payments]
---

## Overview

Adyen’s 2026-12-27 guide covers peak-season preparation for in-person payments on terminals and Mobile solutions. Its terminal software recommendations apply to the 2026 Christmas and end-of-year season (lines 19–23, 74–76).

## Key takeaways

Review regions, currencies, refund and chargeback support, and test payment methods. Adyen discourages last-minute additions. Mobile solutions do not support every payment method available on Adyen payment terminals. Configure terminal manual key entry in case all other card entry methods fail (lines 25–41).

Order early to allow for delivery, assignment, boarding and testing. Test backup terminals, recharge stored batteries and verify connectivity. Check Mobile device requirements. Adyen recommends the latest available Mobile SDK version. Each version expires six months after release (lines 43–65, 99–105).

Check terminal versions by update strategy and device family. Adyen lists two automatic rollout pauses and a longer optional pause through the account manager (lines 74–97).

Enable offline payments ahead of temporary outages. Terminal Offline EMV checks the PIN against the chip and depends on issuer-configured card approval. Terminal Store and forward skips verification and carries higher issuer-decline risk. Mobile Store and forward requires Adyen’s device security attestation before connectivity is lost and cannot complete offline PIN transactions (lines 107–122).

Cellular failover switches a terminal to cellular when primary internet access fails. For live cloud Terminal API integrations, use the correct regional endpoint closest to each store (lines 124–136).

> [!info] Documentation changes
> The 2026-09-15 capture scoped terminal software guidance to the 2025 season. It listed November 24–December 7, 2025 and the internally reversed December 22, 2026–January 4, 2026 as automatic rollout pauses, with an optional November 3, 2025–January 11, 2026 pause (lines 74–83). The 2026-12-27 capture gives a separate 2026-season schedule of November 23–December 6, 2026 and December 21, 2026–January 3, 2027, with an optional November 2, 2026–January 10, 2027 pause through the account manager (lines 74–83). It does not resolve the intended earlier dates. For automatic updates, the 2026-09-15 capture recommended v.120.4 for non-Android terminals except UX300 and UX410 at v.100, and v.121.8 for Android terminals except S1E and S1EL at v.107. Manual updates had one Long Term Support list of v.114, v.117 or v.120 (lines 85–94). The 2026-12-27 capture specifies v1.120.17 with ADK 4.10 for Verifone Engage and v1.135.2 for Android, retaining separate automatic recommendations of v1.100 for UX300 and UX410 and v1.107 for S1E and S1EL. Manual recommendations now distinguish Android v1.126, v1.130 or v1.133 from Verifone Engage v1.120 (lines 85–97). The Engage recommendation cannot be extended to every non-Android terminal. Payment-method review and testing, Mobile coverage limits, manual key entry, hardware preparation, Mobile SDK expiry, outage restrictions and live cloud endpoint guidance remain materially unchanged (2026-09-15, lines 25–65, 96–133 and 2026-12-27, lines 25–65, 99–136).

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen in-person **peak-season preparation guide** addresses payment-method review, terminal fleets and Mobile devices, software versions, offline resilience, cellular failover, and regional live cloud Terminal API endpoints. It is operational planning advice in a 2026-09-15 snapshot, with terminal-software details expressly scoped to the **2025 Christmas and end-of-year peak season**. It does not show an account's settings, device readiness, payment authorization, capture, or settlement.

### Key takeaways · 2026-09-15

- Review regional payment-method and accepted-currency settings, refund/chargeback fit, and test methods ahead of the rush. Adyen advises against adding methods immediately before peak season because testing takes time. Mobile solutions do not support every method available on Adyen terminals. Manual key entry is a suggested fallback when chip, NFC, and swipe cannot read a card; its separate configuration guide controls setup.
- Order terminals early enough for delivery, assignment, boarding, and testing. Prepare backup devices; recharge stored terminal batteries and check internet, battery, and basic functionality. Mobile devices must meet their Android or iOS solution's separate requirements.
- Check terminal software and Mobile SDK versions. The listed terminal version recommendations and automatic-rollout pauses are dated **2025-season guidance**, not proof of any terminal's current installed version. The raw's second no-rollout interval reads `December 22, 2026 - January 4, 2026`, an internally reversed range; verify any scheduling decision with Adyen rather than normalizing it. The page says each Mobile SDK version expires six months after release, without proving which version is currently available.
- Internet access is ordinarily needed for transactions. The page recommends enabling offline payments for a temporary outage, distinguishing terminal **Offline EMV** (card/issuer-dependent) from **Store and forward** (terminal approval without verification and higher issuer-decline risk). Mobile offline Store and forward requires prior device-security attestation by Adyen's platform and cannot complete offline transactions with PIN. These paths do not establish eventual issuer approval or funds.
- Cellular failover switches a capable terminal from its primary internet connection to cellular, subject to the separate scenario and configuration guides. For a **live cloud-communication Terminal API** integration, Adyen recommends the geographically closest correct regional endpoint for each store/integration; this is guidance, not evidence of deployed endpoint choice or connectivity.

### Detail locators · 2026-09-15

- Raw lines 25–41, `Payment methods` and `Configure manual key entry`: method, region/currency, testing, Mobile-method and MKE qualifications.
- Raw lines 43–65, `Hardware`: ordering lead time, assignment/boarding, backup hardware and terminal checks.
- Raw lines 67–102, `Software`: 2025-season terminal freeze/version table, internally inconsistent date, six-month Mobile SDK expiry and device updates.
- Raw lines 104–119, `Offline payments`: terminal Offline EMV versus Store and forward, Mobile prior-attestation and no-offline-PIN conditions.
- Raw lines 121–133, `Cellular failover` and `Regional endpoints for cloud communication`: network fallback and live cloud endpoint scope.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-terminal-management]] — fleet ordering, assignment, boarding and software administration.
- [[adyen-terminal-api]] — distinct POS message and cloud-communication integration boundary.
- [[adyen-mobile-pos]] — Mobile solution requirements and SDK routes.

## Raw Sources

- [[raw/adyen/docs/industries/peak-season/in-person-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/industries/peak-season/in-person-payments/2026-09-15|Peak-season in-person payments, fetched 2026-09-15]]

---
title: "Adyen · Platform onboarding guidelines · Australia"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/australia"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/australia/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ Australian onboarding guide explains how to prepare organization, individual and payout bank account information, resolve verification errors and obtain supporting documents from users when automatic checks fail.

## Key takeaways

Adyen attempts automatic verification and starts a manual review if it fails. Correct mismatches and resubmit the information. If verification still fails, ask your user for the relevant supporting document and wait for Adyen to complete its review, which usually takes 24–48 hours (lines 19–27).

For registered businesses, the guide lists the legally registered name, nine-digit ACN, eleven-digit ABN and registered entity type for verification. Enhanced due diligence can require ownership information. If accurate information fails automatic verification, the user must supply an ASIC or ABN document containing the legal name and ACN (lines 31–57). Use the full ASIC name and enter any trading name separately. Check the entity type through ABN Lookup. For trusts, select Trust at the initial setup instead of following the organization flow. Onboard the trustee with its own ACN as the main legal entity and use its full legal name (lines 71–73).

Adyen verifies individual and sole proprietor account holders. For organizations it verifies all associated ultimate beneficial owners through control or ownership, at least one signatory and every director. Checks cover full legal name, birth date, passport or driver's license number and primary country of residence through address details (lines 77–89). If accurate details fail automatic verification, the user must provide ID. Adyen prefers a signed passport or both sides of a driver's license. Other options include KeyPass ID, a photo card and qualifying Australian state proof of age cards. Distinguish the license number from the card number, which changes on renewal. Use a clear original image or direct scan with all details visible. Indirect copies cannot be verified (lines 93–106, 116–117).

For the user's payout account, you can offer recommended instant verification with Fiskil through Hosted Onboarding or the Create Transfer Instrument component. The user starts verification by logging in to mobile banking. If Adyen cannot automatically verify the details, the user must supply a bank document for manual review (lines 121–131). The document must show the matching account holder name, account number and licensed institution's name or logo. Statements, bank letters and direct deposit forms must show an issue date within the last 12 months. Direct deposit forms also need a bank stamp or signature. Online banking screenshots, voided checks and deposit slips require no date (lines 133–147).

The payout account generally must be held in the onboarded legal entity's name. Adyen cannot disburse to accounts held by individuals, subsidiaries or parent companies without an exception. The guide permits sole proprietorship payouts to the owner and payouts under a genuine registered trading name. Onboard a separate account holder for each distinct legal entity. Adyen rejects credit card photos, emails, edited or personalized documents and outdated documents. It recommends bank statements or voided checks for their higher pass rates (lines 157–158).

> [!info] Scope and limitations
> The Australian guide gives a usual manual review time of 24–48 hours, without guaranteeing a deadline or approval. A user's mobile banking login starts Fiskil verification. If Adyen cannot automatically verify the payout account, the user must provide a bank document for manual review (lines 19–27, 121–131).

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/australia/2026-12-27|December 27, 2026 snapshot]]

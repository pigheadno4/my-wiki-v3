---
title: "Adyen Issuing authorisation holds"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/payment-stages/authorisation-holds"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/payment-stages/authorisation-holds/2026-12-27.md"
  - "adyen/docs/issuing/payment-stages/authorisation-holds/2026-09-15.md"
tags: [adyen, issuing, authorization, holds, cards]
---

## Overview

For Adyen-issued cards, a hold reserves funds on the cardholder’s balance account until capture, merchant cancellation or automatic expiry. Only the processing merchant can request reversal, even after approval. The platform cannot cancel an existing authorisation or change its expiry. Transaction rules can prevent future authorisations (2026-12-27, lines 19–33).

## Key takeaways

On receipt, Adyen sends balancePlatform.transfer.created with authorisationType and the merchant category code (MCC). At expiry, Adyen restores the available balance and sends balancePlatform.transfer.updated. The merchant can still capture later, and Adyen must process every capture request regardless of authorisation status (lines 31–38, 84–88).

Outside Japan, Visa expiry is 31 days for cruise, lodging or vehicle rental, 3 days for US commuter transportation, bus or railway merchants, and 7 days otherwise. For card-not-present transactions only, Visa may extend an authorisation to up to 30 days at the acquirer’s request across MCCs (lines 40–52).

At Japanese merchants, Visa matching windows depend on transaction type, card issuance location and any Estimated Auth category override. These compliance windows do not determine release dates. Funds can remain held for up to 30 days (lines 54–70).

Mastercard pre-authorisations expire after 30 days. Merchants can adjust the amount or extend it unchanged for another 30 days. Final or default authorisations expire after 7 days (lines 72–82).

> [!warning] Contradiction
> Conflict in the Visa table’s geographic scope. The 2026-09-15 table listed any merchant location for the 31-day and 7-day rows and gave no Japan exception (lines 40–50). The 2026-12-27 guide expressly limits that table to transactions outside Japan (lines 40–52). For merchants in Japan it adds matching compliance windows and says funds can remain held for up to 30 days (lines 54–70). Neither the old table nor the new matching windows establish a Japanese hold release date. Merchant-only reversal, expiry notifications, the conditional Visa card-not-present extension, Mastercard timing and capture after expiry remain unchanged (2026-09-15, lines 21–38, 50–68 and 2026-12-27, lines 21–38, 52, 72–88).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen Issuing page explains holds on a cardholder's balance account after an Adyen-issued-card authorisation, who may reverse a hold, scheme-specific expiry, and the continued capture risk after expiry. A hold reserves the authorized amount until capture or release; release follows merchant cancellation or expiry. It is guidance for explaining held but uncaptured funds, not evidence of a particular card payment or balance. [[adyen]] [[adyen-issuing]]

### Key takeaways · 2026-09-15

- **Only the processing merchant** can request an authorisation cancellation/reversal; Adyen, acting as issuer, and the platform cannot cancel an existing authorisation or change its expiry timeline on their own. Adyen releases the hold to the cardholder's available balance after the merchant request. Transaction rules can prevent unwanted *future* authorisations, not reverse an existing one. A merchant may cancel even after Adyen approved, and cardholders should ask the merchant why it cancelled. See raw lines 21-27.
- Expiry happens automatically. On expiry Adyen returns the reserved amount to available balance and sends `balancePlatform.transfer.updated`. The initial `balancePlatform.transfer.created` includes `authorisationType` and merchant category code (MCC), which help determine the expiry period. See raw lines 29-38.
- For Visa, the dated table says cruise/lodging/vehicle rental authorisations expire after 31 days; US commuter/bus/railway after 3 days; otherwise after 7 days, based on MCC and merchant location. A separate card-not-present provision allows Visa to extend an authorisation up to 30 days when the acquirer requests it; it is not limited to the table's MCCs. See raw lines 40-50.
- For Mastercard, a pre-authorisation expires after 30 days and the merchant can adjust its value or extend it for another 30 days at the same value; final/default authorisations expire after 7 days. See raw lines 52-62. These are the source snapshot's scheme timelines, not live guarantees.
- **Expiry is not a promise that the returned amount is safe from later capture.** The processing merchant can still submit a capture after expiry, and the page says Adyen as issuer must honor/process each capture request regardless of authorisation status. See raw lines 64-68.

### Detail locators · 2026-09-15

- Cancellation ownership and examples: raw lines 21-27.
- Expiry webhook and source fields: raw lines 29-38.
- Visa MCC/location and conditional card-not-present timing: raw lines 40-50.
- Mastercard pre/final/default timing and adjustment: raw lines 52-62.

### Related · 2026-09-15

- [[adyen-issuing]] — main Issuing concept.
- [[source-adyen-docs-issuing-payment-stages]] — card payment lifecycle and funds stages.
- [[source-adyen-docs-issuing-authorisation-transaction-rules]] — future authorisation decisions.

## Raw Sources

- [[raw/adyen/docs/issuing/payment-stages/authorisation-holds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/payment-stages/authorisation-holds/2026-09-15|Adyen Authorisation holds, captured 2026-09-15]]

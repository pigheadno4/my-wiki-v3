---
title: "Adyen POS Cardholder Verification Methods"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/cardholder-verification-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/cardholder-verification-methods/2026-12-27.md"
  - "adyen/docs/point-of-sale/cardholder-verification-methods/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, cardholder-verification, pin, signature, contactless]
---

## Overview

The 2026-12-27 Adyen guide covers credit and debit card verification on payment terminals integrated through Terminal API. The terminal checks PIN offline with the EMV chip or online with the issuer. Online PIN is encrypted, while offline PIN can be encrypted or plaintext. Magnetic-stripe eftpos requires PIN (lines 16–29, 39).

## Key takeaways

Adyen Support enables PIN bypass for use with eligible cards. Bypass increases lost or stolen card fraud risk and can shift chargeback liability to the merchant (lines 43–47).

Signature prompting depends on configuration and card support. Authorization precedes the prompt, so shopper cancellation leaves it intact. For manual review, the POS retrieves CapturedSignature from PaymentResponse and prompts staff to verify it. Rejection requires a refund unless a configured capture delay permits authorization cancellation (lines 56–86).

The card's CVM list specifies applicability and failure handling. The live and test lists are examples. The second hexadecimal character of cardHolderVerificationMethodResults identifies the method (lines 90–193).

Above the contactless CVM limit, the detailed NFC passage allows card-selected signature or PIN despite the blanket PIN statement. PIN requires online processing. Reader and offline authorization limits are separate. Customer Area lists changing CVM limits, which terminals apply automatically (lines 31–37, 197–211).

> [!warning] Contradiction
> Conflict within both captures remains. The wiki reads the blanket online PIN statement at 2026-09-15 line 31 and 2026-12-27 line 31 as inconsistent with each capture's line 211, where the NFC card chooses signature or PIN above the CVM limit. Only the PIN branch expressly rules out offline processing on that basis. The 2026-10-13 wiki summary at line 21 overstated the lookup instruction by saying the limit must be read in Customer Area. Both captures give that lookup route without making it mandatory (2026-09-15 and 2026-12-27, lines 33–37 and 202). The September capture specified pickup at the next maintenance call (2026-09-15 line 203). December says the terminal automatically picks up and applies changes and refers elsewhere for timing (2026-12-27 line 203). Neither immediate application nor a change in actual rollout timing follows. PIN bypass wording changed without changing card eligibility or possible liability transfer (both dates, lines 43–47). The setup row still advises familiarity with payment methods (both dates, line 25). Signature review and conditional authorization cancellation remain unchanged (both dates, lines 56–86).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen POS guide describes cardholder verification methods (CVMs) for credit and debit cards used on Adyen payment terminals in a Terminal API integration. It covers online/offline PIN, PIN bypass, signature handling, the card-encoded CVM list and response result, and contactless limits. The pinned webpage was captured 2026-09-15 and records `last_modified` 2025-11-21; it is not a current limit table or a general PSD2/SCA, wallet device-CVM, or CDCVM specification.

### Key takeaways · 2026-09-15

- The terminal can verify a shopper's PIN offline with the EMV chip or online with the issuer. Online PIN is enciphered; offline PIN may be enciphered or plaintext. The card's CVM list supplies methods, failure behavior and applicability conditions, and the terminal selects a supported applicable method. The live Mastercard and test-card CVM lists in this guide are examples, not universal card or region rules.
- PIN bypass must be enabled with Adyen Support and applies only to cards that allow it; the guide warns of lost/stolen-card fraud and possible issuer-to-merchant chargeback liability shift. Support is also the route for regional card eligibility and optional on-terminal bypass instructions.
- Major schemes named in the snapshot treat signature as optional for card-present transactions. Terminal prompting depends on configuration and card support; some cards will not prompt even when the setting is enabled. The merchant checks a signature against the card or other identification. In a Terminal API flow, authorization already exists when the signature prompt appears and the terminal approves even if the shopper cancels that screen. A merchant-owned manual check must inspect `CapturedSignature` in `PaymentResponse`; if staff declines, refund is needed unless the merchant has set a capture delay that permits cancellation of the authorization instead. The source recommends that delay, rather than requiring it.
- The POS receives the resulting CVM in hexadecimal `cardHolderVerificationMethodResults`; the second character identifies the CVM using the source's lookup table. Contactless CVM, reader and floor limits are distinct settings. The current CVM limit must be read in Customer Area at **Devices > Device settings > Payment features > Contactless cards**; limits can change and a changed limit arrives at the terminal on a maintenance call. The contactless currency is the country/region currency of the store.
- **Source conflict:** the early PIN section says an above-limit contactless payment always needs online PIN, but the detailed NFC section says the card indicates whether signature or PIN is required after the terminal requests CVM; if PIN is selected, it is Online PIN and that transaction cannot be processed offline. Preserve the detailed condition rather than assuming every above-limit NFC transaction uses PIN. The guide does not explain device-based CVM/CDCVM or translate these terminal CVMs into PSD2 SCA outcomes.

### Detail locators · 2026-09-15

- `## Requirements`, `## Personal Identification Number (PIN)`, `### PIN bypass` — Terminal API scope, offline/online PIN, changing CVM limit lookup, eftpos magnetic-stripe PIN condition, bypass eligibility and risk.
- `## Signature`, `### Implementing a manual signature check` — optional scheme signature, card support, Customer Area toggle, already-authorized prompt, `CapturedSignature`, staff check, refund and advised capture-delay path.
- `## CVM lists`, `### CVM list live example`, `### CVM list test example` — card-encoded code/type/condition, live Mastercard illustration, test-card amounts in minor units, currency/DCC-dependent selection.
- `## CVM results` — `cardHolderVerificationMethodResults` second-character mapping.
- `## Contactless (NFC) transactions and CVM` — current Customer Area limit, reader/currency/floor settings and the more conditional description of card-selected signature versus online PIN above the CVM limit.

### Related · 2026-09-15

- Company: [[adyen]]
- POS interface and PaymentResponse context: [[adyen-terminal-api]]
- Separate online-payments SCA/3DS domain: [[adyen-psd2-sca-and-3d-secure]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/cardholder-verification-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/cardholder-verification-methods/2026-09-15|2026-09-15 Adyen POS cardholder-verification guide snapshot]]

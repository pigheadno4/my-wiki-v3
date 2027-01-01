---
title: "Adyen standalone terminal solution"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/standalone"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/standalone/2026-12-27.md"
  - "adyen/docs/point-of-sale/standalone/2026-09-15.md"
tags: [adyen, point-of-sale, standalone-terminals, in-person-payments]
---

## Overview

Adyen’s standalone solution lets merchants initiate in-person transactions directly on a payment terminal without a POS app or development or integration work. Merchants can also enable standalone use on integrated terminals as a fallback when they temporarily cannot initiate payments from the POS app (2026-12-27, lines 17–21).

## Key takeaways

Card schemes require merchants to be able to provide a printed receipt, so standalone terminals must have a built-in printer. Adyen recommends the Android PCI PTS6 models S1F2, S1F2L and S1F4Pro for new purchases. All three support 3G and 4G. The PCI PTS5 models V210, V240m Plus (Brazil), V400c Plus and V400m remain usable (2026-12-27, lines 25–38).

Supported features include card, NFC wallet, QR wallet, MKE and MOTO payments, tipping, cancellation of an in-progress payment, refunds, offline payments and store-configured surcharges. On Android standalone terminals, users can activate an accessible payment with headphones, the accessibility button or a key combination if a keypad is present (2026-12-27, lines 40–62).

Merchants can view and print day or shift totals and reprint receipts. Standalone use excludes shopper recognition and tax-free shopping. Merchants must manually reconcile standalone transactions against sales and returns (2026-12-27, lines 64–66).

> [!info] Documentation changes
> On 2026-09-15, lines 17–25 described direct terminal initiation and advised enabling cellular connectivity or offline payments on a standalone terminal when the POS app could not communicate with integrated terminals. On 2026-12-27, lines 17–21 explicitly allow merchants to enable standalone use on integrated terminals when POS app initiation is temporarily unavailable. Lines 74–76 add a dedicated fallback guide. The revised overview does not establish that the earlier connectivity conditions were abolished or that fallback happens automatically.
>
> The built-in printer requirement remains. The 2026-09-15 selection list at lines 29–35 becomes a recommendation for three Android PCI PTS6 models, including the newly listed S1F4Pro, while four PCI PTS5 models remain usable (2026-12-27, lines 25–38). The December guide specifies Android for accessible payments and requires a keypad for the key combination (2026-09-15, lines 57–61 and 2026-12-27, line 60).
>
> The earlier wiki summary of the 2026-09-15 guide overstated the reconciliation obligation by referring broadly to POS transactions. The September passage concerns transactions under the standalone solution (line 67), and the 2026-12-27 guide explicitly limits that instruction to standalone POS transactions (line 66). Both guides distinguish cancellation of an in-progress payment from a refund and retain the same feature exclusions (2026-09-15, lines 51–53 and 67 and 2026-12-27, lines 54–56 and 66).

## Related

- [[adyen]] · [[adyen-standalone-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's standalone solution initiates in-person payments directly on a payment terminal without a POS app or POS-system integration. The pinned 2026-09-15 webpage describes it as a route without development or integration work, and as a possible fallback when a POS app cannot communicate with integrated terminals. This source is a dated solution overview, not a current terminal, market, account-eligibility, security, or payment-result confirmation. [[adyen]] · [[adyen-standalone-terminals]]

### Key takeaways · 2026-09-15

- **Scope:** Staff initiate transactions on the standalone terminal itself. This differs from a merchant POS app sending Terminal API messages to an integrated terminal. The page directs implementation and operation questions to its linked build and use guides.
- **Fallback condition:** If a POS app cannot start a transaction on its integrated terminal, the page proposes a standalone terminal with cellular connectivity or offline payments enabled. The particular failure and the selected connectivity/offline path matter; the passage does not promise that any network outage will permit a payment or that an offline payment will later succeed.
- **Printer and listed models:** The page says card-scheme receipt compliance requires the ability to give a printed receipt, so standalone use is limited to terminals with a built-in printer. Its listed models are S1F2, S1F2L, V210, V240m Plus (Brazil), V400c Plus, and V400m. Check current support and country suitability before selection.
- **Supported functions in this snapshot:** The page lists card and NFC-wallet payments; QR-wallet, MKE and MOTO payment routes; tipping; in-progress cancellation; refunds; offline payments; accessibility activation; store-configured surcharge; day/shift totals; and receipt reprinting. Specific procedures and eligibility belong to the linked feature guides and terminal configuration. The overview itself is not proof that each listed method is enabled for a merchant or terminal.
- **Operational limits:** The page excludes shopper recognition and tax-free shopping from this solution and says merchants must manually reconcile POS transactions against sales and returns.

### Detail locators · 2026-09-15

- **Identity and setup model:** raw lines 15–21, `# Standalone solution`.
- **Fallback and prerequisites:** raw lines 23–25, `## Fallback`; follow the linked cellular-failover or offline-payment guide for their separate conditions.
- **Receipt constraint and models:** raw lines 27–35, `## Compliance and supported terminals`.
- **Feature list and operational exclusions:** raw lines 37–67, `## Supported features`. Linked feature procedures are navigation, not established behavior from this page alone.
- **Build and use routes:** raw lines 69–77, `## Next steps`.

### Related · 2026-09-15

- [[adyen-standalone-terminals]] — provider concept for the direct-terminal solution and its boundaries
- [[adyen-terminal-api]] — separate POS-app-to-terminal message integration
- [[source-adyen-docs-point-of-sale-what-we-support-solutions]] — broader in-person solution comparison

### Related raw API references · 2026-09-15

The next-step standalone build and use pages and linked cellular, offline, feature, and terminal-selection guides are routes from this overview; their content was not read for this entry.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/standalone/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/standalone/2026-09-15|Standalone solution, fetched 2026-09-15]]

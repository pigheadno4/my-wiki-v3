---
title: "Adyen Terminal API receipt generation"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/basic-tapi-integration/generate-receipts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/basic-tapi-integration/generate-receipts/2026-12-27.md"
  - "adyen/docs/point-of-sale/basic-tapi-integration/generate-receipts/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, receipts, payment-receipt, receipt-language, card-scheme-compliance]
---

## Overview

Adyen’s December 27 guide covers Terminal API receipt generation for payment terminals and mobile solutions. The payment result’s PaymentReceipt supplies CustomerReceipt for shoppers and CashierReceipt for merchants, signature collection or reconciliation. The POS app can print, display or email shopper receipts. Standalone terminals print automatically outside a POS integration (lines 19–30, 155–158).

## Key takeaways

Adyen strongly recommends using unaltered Terminal API receipt data for shoppers. Merchants who override it or validate values against a hard-coded list must maintain scheme compliance. Noncompliance can lead to chargebacks. For non-Latin request characters, URL-decode PaymentReceipt before printing (lines 34–44).

On POS-integrated terminals with built-in printers, ReceiptHandler in the payment request suppresses terminal printing. The POS app can use another printer or email. Customer Area or Management API receipt settings govern printing by outcome and recipient, shopper prompts and receipt content (lines 52–72).

Mobile solutions fall outside the virtual display and built-in printer instructions. Contact Support for mobile receipt-language changes. Terminal language selection differs by recipient and skips excluded languages (lines 30, 78–90, 104–126).

Receipt keys vary by transaction, result, verification method, issuer and store location, and payment method. Support can enable cardholderName for merchant receipts only (lines 160–169, 188).

> [!warning] Contradiction
> Conflict in the wiki’s reading of automatic printing. The 2026-10-13 wiki summary described built-in printers as normally printing and presented ReceiptHandler without an explicit POS-integration condition. The 2026-09-15 guide described automatic printing and the tender option but already allowed shoppers to decide after a transaction (lines 52–63). The 2026-12-27 guide explicitly limits the option to POS-integrated terminals and makes printing depend on integration and settings (lines 52–61, 65–72). Its statement that the terminal will print without ReceiptHandler (line 56) cannot safely be read as a guarantee across outcomes, recipients and shopper choices. Standalone automatic printing remains separate in both captures (line 21).
>
> The earlier wiki also overstated the compliance trigger as hard-coding accepted values. Both captures specify overriding generated data or validating values against a hard-coded list (2026-09-15 and 2026-12-27, line 40). December specifies Terminal API certification and recommends unaltered response data for shopper receipts (both captures, lines 34–38).
>
> September listed payment terminals and already directed mobile language changes to Support (2026-09-15, lines 29–30, 90). December explicitly includes mobile solutions, excludes the two terminal display and printing sections for mobile, and adds Android and iOS navigation (2026-12-27, lines 29–30, 82). The terminal fallback flows and payment-method-dependent receipt keys remain unchanged (2026-09-15, lines 94–98, 146–160, 162–230 and 2026-12-27, lines 86–90, 155–169, 171–239). The changed printer examples establish no model withdrawal (both captures, line 52).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs page explains receipt data in a Terminal API transaction response, generation of shopper and merchant receipts, and printing or alternate delivery on terminals with a built-in printer. It also covers receipt-language selection and the catalog of possible `PaymentReceipt` keys. See [[adyen]] and [[adyen-terminal-api]]. Standalone terminals are described separately as automatically printing their own compliant receipt; that statement does not make them POS-integrated Terminal API clients. A receipt or a listed `approved`, `refused`, or `void` key is transaction-result data, not evidence here of capture, settlement, or funds received.

### Key takeaways · 2026-09-15

- In a Terminal API payment result, `PaymentReceipt.CustomerReceipt` supplies data for a shopper receipt; `CashierReceipt` supplies a merchant receipt and can also support signature collection or reconciliation. A POS app can print, show, or email shopper receipt values. The generated key-value content varies with transaction type and result, cardholder verification method, issuer and store country/region, and payment method. The table lists keys that *can* appear; it is not a mandatory-field list for every receipt.
- Card-scheme receipt requirements vary by scheme and country/region and may change. Adyen says its generated receipts are certified by supported schemes and strongly recommends using the generated receipt data without alteration. A merchant that overrides that data or hard-codes accepted values is responsible for ongoing scheme compliance; a noncompliant receipt can lead to a chargeback. This snapshot is not a fresh independent compliance or legal determination for any merchant.
- If a Terminal API request contains characters from a non-Latin script, the page says those characters are URL-encoded; URL-decode the response `PaymentReceipt` before printing them. This is a receipt-rendering condition, not a general instruction to decode arbitrary payment-response fields.
- A terminal with a built-in printer, such as the cited V400m or V400c, normally prints from Terminal API receipt data. With the `ReceiptHandler` tender option in the payment request, that terminal does not print; the POS app can route the receipt data to its printer or email the shopper. A Customer Area **Ask before printing** setting lets the shopper choose printing after a transaction. Wide-screen multimedia terminals are separately linked for virtual display, without a guarantee that every terminal supports it.
- Merchant and shopper receipt-language flows differ. A Support-configured receipt language takes precedence for each. Without it, the merchant receipt uses the terminal primary language, then English if primary is absent. The shopper flow next considers card-issuer country/region language, then a shopper-selected secondary terminal language, primary language, and English fallback; excluded languages are skipped. Support is needed for a merchant or shopper receipt language different from the terminal's primary/secondary languages.
- The key table includes `cardholderName` only on the merchant receipt when Support enables it; it is absent by default. Other entries, such as preauthorization and funding source, also have enablement conditions. Do not mirror the full key table onto a shopper receipt or treat any example key as guaranteed.

### Detail locators · 2026-09-15

- POS response and standalone-terminal distinction: `# Generate receipts`, raw lines 15–21; Terminal API requirement and language setup pointer: `## Requirements`, lines 23–30.
- Scheme/region compliance warning and responsibility for overrides: `## Generating compliant receipts`, raw lines 32–40. Non-Latin request-character decoding: `## URL encoding`, lines 42–44.
- Virtual display and printer behavior, `ReceiptHandler`, shopper print prompt: raw lines 46–65.
- Merchant/shopper language configuration and fallback order: `## Changing the receipt languages`, raw lines 67–100; diagram repeats the flow at lines 102–142.
- `PaymentReceipt` roles and dynamic field conditions: `## Receipt data`, raw lines 144–160. Possible key catalog and field-specific enablement, including `cardholderName`: lines 162–230.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-terminal-api]] — Terminal API payment-response and POS integration route; GitHub implementation versions remain separate.

### Related raw API references · 2026-09-15

- The raw page links to the payment-response guide, tender options, terminal feature configuration, virtual receipt display, terminal models, and mobile receipt-language guidance. Those targets are navigation until independently read; see raw lines 29–30, 46–56, 69–90, and 232–235.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/basic-tapi-integration/generate-receipts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/basic-tapi-integration/generate-receipts/2026-09-15|Adyen Docs: Generate receipts (2026-09-15 snapshot)]]

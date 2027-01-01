---
title: "Adyen Docs: MOTO payments on POS terminals"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mail-and-telephone-order-moto"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mail-and-telephone-order-moto/2026-12-27.md"
  - "adyen/docs/point-of-sale/mail-and-telephone-order-moto/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, moto, card-not-present, avs]
---

## Overview

Adyen describes card-not-present Mail Order/Telephone Order (MOTO) payments on standalone or Terminal API terminals. Shoppers provide order and payment details by regular mail (excluding email), fax or telephone. Staff key the card number and CVC into the terminal. The flow also covers virtual JCB credit cards. Merchants bear full fraud chargeback liability without a liability shift (2026-12-27, lines 26, 34, 45).

## Key takeaways

Customer Area self-enablement requires Merchant POS Terminal Management Admin. Franchise businesses must contact Support. Adyen checks business eligibility and submission of business-specific PCI DSS documents. Either failure blocks enablement. Platforms must assign terminals to a store configured with the legal entity’s business line (2026-12-27, lines 21–22, 35–41, 68–80).

If adding a terminal tip would make the final authorized total exceed the optional MOTO maximum, the terminal warns staff. They can continue with the maximum allowed tip (lines 82–86).

The integrated POS sends tenderOption=MOTO in SaleData.SaleToAcquirerData as key-value data or Base64-encoded JSON. Optional AVS excludes Android and legacy terminals. Issuers may authorize despite a mismatch. With capture delay, merchants can cancel an untrusted authorization before capture. Cancellation changes the status to SentForRefund. On standalone terminals with AVS, if staff select Decline after issuer authorization, Adyen cancels the authorization or refunds an already captured payment (lines 37–38, 51–64, 88–96, 100–111, 186–194, 240–244).

> [!warning] Contradiction
> Conflict in the 2026-10-13 wiki’s interpretation concerns AVS configuration and the cancellation window. The wiki explicitly called capture delay optional on line 18 and AVS optional on line 19. Its statement that both needed separate configuration overstated the evidence for an independent AVS enablement step. Both captures group the features in a setup reminder, but the detailed steps specify additional-data selections to receive results when using AVS and make capture delay optional. The wiki’s post-authorization advice on line 21 omitted the configured-delay condition it gave on line 19. A configured delay allows the merchant to cancel before capture. SentForRefund records the cancellation status and does not establish a completed refund. Both guides explicitly describe a refund after capture when staff select Decline on a standalone terminal with AVS following issuer non-decline (2026-09-15, lines 31, 42–55, 73–81, 225–229 and 2026-12-27, lines 40, 51–64, 88–96, 240–244).
>
> The 2026-10-13 wiki also understated testing as navigation only on lines 22 and 29. Both captures instruct testers to enter the linked AVS test-card details at the terminal (2026-09-15, lines 231–236 and 2026-12-27, lines 246–251).
>
> On 2026-09-15, the guide required SAQ B-IP, described self-enablement for select merchants, directed merchants without the toggle to Support and offered an optional transaction maximum (lines 30–32, 59–71). On 2026-12-27, the required PCI DSS documents depend on business type. The guide directs merchants to their Account Manager to identify them, names the Customer Area admin role, excludes franchises from self-enablement and says failed business eligibility or document checks block enablement. It clarifies that adding a terminal tip triggers a warning if the final authorized total would exceed the configured maximum. Staff can continue with the maximum allowed tip (lines 21–22, 35–41, 68–86). The revision does not establish that B-IP ceased to apply to every business.
>
> Both captures retain the Platforms store requirement, card-not-present ordering channels, terminal entry flow, merchant fraud liability and AVS limitations (2026-09-15, lines 19, 27–32, 36, 85–96, 171–179 and 2026-12-27, lines 26, 34–41, 45, 100–111, 186–194).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs guide describes **Mail Order/Telephone Order (MOTO)** as a **card-not-present** transaction where a shopper gives order and card details by regular mail (not email), fax, or telephone. In its Terminal API path, a POS payment request carries the `MOTO` tender option and the payment terminal prompts **staff** to key in the card number and CVC. The page also covers a standalone-terminal path and mentions virtual JCB cards. A terminal used for manual entry does not make the shopper/card present, and this is not an ordinary online Checkout API flow. See [[adyen-terminal-api]], [[adyen-pci-dss-compliance]], and [[adyen]].

### Key takeaways · 2026-09-15

- **Enablement and compliance:** the stated integration types are Terminal API with payment terminals or standalone. The page requires completing PCI DSS **Self-Assessment Questionnaire B-IP** as part of the commercial contract. Selected merchants can enable `Allow MOTO payments` themselves in Customer Area; otherwise contact Support. A `MOTO max amount` can be configured. Adyen for Platforms must assign terminals to a store configured with the legal entity's business line. AVS and optional capture delay need separate configuration. These instructions do not prove a specific merchant has MOTO enabled or meets PCI scope. [Raw: Requirements; Configure MOTO, AVS, and capture delay]
- **Fraud and verification:** the guide calls MOTO insecure, says there is **no liability shift**, and assigns the merchant full liability for fraud chargebacks. Optional AVS prompts staff for the shopper's postal code and house number; the issuer may authorize despite incomplete address match. AVS support is listed for American Express, Discover, Mastercard, and Visa, and other issuers in the US, UK, and Canada; AVS checks are unavailable on Android and legacy payment terminals. A configured capture delay can allow cancellation after reviewing the AVS result. [Raw: Risk management; Address verification service; Requirements]
- **Terminal API request and response:** for an integrated POS, put `tenderOption=MOTO` in `SaleData.SaleToAcquirerData`, either as a key-value pair or Base64-encoded JSON. Staff then enter PAN and CVC on the terminal; if AVS is enabled, they enter address data there too. The `PaymentResponse` identifies keyed entry and `posEntryMode=MKE`; configured AVS data appears as `avsResult` and `avsResultRaw`. The sample request/response values and Java code illustrate the flow, not card-scheme, merchant, or environment eligibility. [Raw: Make a MOTO payment]
- **After authorization:** an inconclusive AVS check can coexist with issuer authorization. The merchant must decide whether to trust the transaction; the guide says to cancel the authorization if not, and that an uncancelled payment will be captured. It specifically warns that cancelling a MOTO authorization changes status to `SentForRefund`. For standalone MOTO with AVS, the terminal presents an Approve/Decline choice after an issuer non-decline; selecting Decline leads Adyen to cancel authorization or refund if already captured. [Raw: Address verification service; Make a MOTO payment]
- **Boundary:** this page does not specify a universal API role, cardholder verification method outcome, or global AVS availability beyond its stated issuer/terminal regions. Its online/point-of-sale AVS test-card link and related pages are navigation, not evidence of production behavior. [Raw: Requirements; Testing MOTO payments; See also]

### Detail locators · 2026-09-15

- Raw `Requirements`, `Risk management`, and `Address verification service` carry the PCI, liability, issuer/region, terminal-model, and Platforms setup qualifications.
- Raw `Configure MOTO, AVS, and capture delay` locates the Customer Area toggle, optional max amount, additional-data options, and capture-delay route.
- Raw `Make a MOTO payment` locates the two tender-option encodings, manual terminal entry, keyed response, AVS result, and cancellation behavior.
- Raw `Testing MOTO payments` and `See also` contain separate test-card/detail links, treated here as navigation only.

### Related · 2026-09-15

- [[adyen-terminal-api]] — existing in-person Terminal API concept hub
- [[adyen-pci-dss-compliance]] — provider PCI scope concept
- [[adyen]] — company and knowledge-status page

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mail-and-telephone-order-moto/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mail-and-telephone-order-moto/2026-09-15|MOTO — Adyen Docs snapshot, 2026-09-15]]

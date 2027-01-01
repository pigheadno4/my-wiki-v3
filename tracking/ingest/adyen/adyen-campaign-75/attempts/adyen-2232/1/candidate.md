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

Adyen describes card-not-present Mail Order/Telephone Order (MOTO) payments on standalone or Terminal API payment terminals. Shoppers provide details by regular mail, excluding email, fax or telephone. Staff key the card number and CVC into the terminal. The flow also covers virtual JCB credit cards. Merchants bear full fraud chargeback liability without a liability shift (2026-12-27, lines 26, 34, 45).

## Key takeaways

Customer Area self-enablement requires Merchant POS Terminal Management Admin. Franchise businesses must contact Support. Adyen checks business eligibility and submission of business-specific PCI DSS documents. Either failure blocks enablement. Platforms must assign terminals to a store configured with the legal entity’s business line (2026-12-27, lines 21–22, 35–41, 68–80).

The optional maximum covers the final authorized amount. An excessive terminal tip triggers a warning and staff can continue with the maximum allowed tip (lines 82–86).

The integrated POS sends tenderOption=MOTO in SaleData.SaleToAcquirerData as key-value data or Base64-encoded JSON. Optional AVS excludes Android and legacy terminals. Issuers may authorize despite a mismatch. With capture delay, merchants can cancel an untrusted authorization before capture. Cancellation changes the status to SentForRefund. On standalone terminals with AVS, selecting Decline after issuer authorization causes Adyen to cancel the authorization or refund an already captured payment (lines 37–38, 51–64, 88–96, 100–111, 186–194, 240–244).

> [!warning] Contradiction
> Conflict in the wiki’s reading of the setup instructions concerns whether AVS and capture delay are mandatory. The 2026-10-13 wiki summary said AVS and capture delay needed separate configuration and described cancellation without repeating the capture-delay condition. Both captures group the features in a setup reminder, but the detailed steps make AVS and capture delay optional. The additional-data settings obtain AVS results when using AVS. A configured delay allows cancellation before capture. Only the standalone AVS Decline branch explicitly promises a refund after capture (2026-09-15, lines 31, 42–55, 73–81, 225–229 and 2026-12-27, lines 40, 51–64, 88–96, 240–244). The earlier wiki also understated the testing instructions as navigation only. Both captures direct testers to enter the linked AVS test-card details at the terminal (2026-09-15, lines 231–236 and 2026-12-27, lines 246–251).
>
> On 2026-09-15, the guide specified SAQ B-IP, limited self-enablement to select merchants, referred merchants without the toggle to Support and described an optional transaction maximum (lines 30–32, 59–71). On 2026-12-27, it requires PCI DSS documents according to business type, directs merchants to their Account Manager for the applicable documents, names the Customer Area admin role, excludes franchises from self-enablement and specifies that failed eligibility or document checks prevent enablement. It clarifies that the optional maximum includes terminal tips in the final authorized amount and describes the warning and permitted tip adjustment (lines 21–22, 35–41, 68–86). This does not establish that B-IP ceased to apply to every business. The terminal entry flow, fraud liability and AVS limitations remain unchanged (2026-09-15, lines 19, 27–29, 36, 85–96, 171–179 and 2026-12-27, lines 26, 34, 37–38, 45, 100–111, 186–194).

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

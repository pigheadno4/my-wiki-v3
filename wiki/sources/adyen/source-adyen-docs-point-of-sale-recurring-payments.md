---
title: "Adyen Docs: Tokenize a POS payment for later online charges"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/recurring-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/recurring-payments/2026-12-27.md"
  - "adyen/docs/point-of-sale/recurring-payments/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, tokenization, recurring-payments]
---

## Overview

The December 27 guide explains how a merchant with a Terminal API integration obtains shopper consent for specific future payments, tokenizes an initial in-person payment and uses the token for later online Checkout payments. Adyen saves the payment details and returns the token (lines 34–45).

## Key takeaways

Review applicable business-model SCA requirements. Where PSD2 applies, the guide requires initial authentication and describes subsequent transactions as exempt. PIN entry is usual, with exceptions for wallets with built-in password or biometric authentication and contactless payments below the CVM limit (lines 36, 49–58).

From terminal software 1.85, send one recurringProcessingModel and a unique, case-sensitive shopperReference of at least three characters without personal information in SaleData.SaleToAcquirerData. The older system remains supported. Never mix both parameter sets in one request (lines 62–86, 121–128).

Enable Recurring details in Customer Area. Save the returned payment-method token and shopper reference together. PaymentToken.TokenValue is a recognition-only card alias (lines 90–108, 190–197, 229–231, 250).

Authenticate Checkout POST /payments with an API key, reuse the token and shopper reference, check for Authorised and send the shopper a receipt. The terminal does not print one for this charge (lines 256–276).

> [!info] Documentation changes
> The 2026-09-15 guide called the later step “Make a recurring online payment” and ended it with the Authorised check (lines 252–272). The 2026-12-27 guide calls it “Make a tokenized online payment,” explicitly covers recurring and card-on-file Checkout charges and adds a merchant receipt step because the request bypasses the terminal even at the point of sale (lines 254–276). Both versions already direct the merchant to the back end with an API key, the payment-method token and the original shopper reference. The earlier guide also linked one-off payments, so the new wording does not establish newly available payment types (2026-09-15 lines 254–270, 2026-12-27 lines 256–270).
>
> The wiki’s 2026-10-13 summary overstated the PIN exceptions by referring broadly to digital wallets and low-value contactless payments. Both captures specify wallets with built-in password or biometric authentication and contactless payments below the CVM limit (2026-09-15 lines 49–54, 2026-12-27 lines 51–56). It also described excluding personal information from shopperReference as advice. Although both parameter tables say “should not,” both initial-payment instructions explicitly prohibit personal information and specify case sensitivity (2026-09-15 lines 67 and 124, 2026-12-27 lines 69 and 126). The wiki’s shortened PaymentResponse.AdditionalResponse path omitted the intermediate Response object shown in both examples (2026-09-15 lines 209 and 237–238, 2026-12-27 lines 211 and 239–240).
>
> The wiki also finds an unchanged discrepancy between the sample request’s UnscheduledCardOnFile and the sample response’s Subscription. Neither capture establishes an automatic model change (2026-09-15 lines 174 and 238, 2026-12-27 lines 176 and 240).

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs webpage explains how a merchant using **Terminal API with payment terminals** can ask for shopper consent, tokenize an initial in-person payment, and use the resulting stored-payment token for a later **online** card-on-file or recurring charge. The later charge goes directly to Adyen's backend through Checkout `/payments`; it is not another Terminal API request to the terminal or its cloud endpoint. See [[adyen-tokenization]], [[adyen-terminal-api]], and [[adyen]].

### Key takeaways · 2026-09-15

- **Consent and authentication:** ask the shopper to opt in for specific future payments before the initial POS request. The page says PSD2 SCA applies to the initial transaction where relevant and describes PIN as usual for POS, with digital-wallet and low-value contactless cases where the terminal will not ask for PIN. Additional business-model SCA requirements and other regulations may apply; the page directs readers to separate guidance and Support for a configured PIN prompt. It does not establish the merchant's regional or regulatory eligibility. [Raw: Requirements; Cardholder consent and authentication]
- **Versioned request boundary:** from terminal software **1.85**, use `recurringProcessingModel` (`CardOnFile`, `Subscription`, or `UnscheduledCardOnFile`) and a unique `shopperReference` in `SaleData.SaleToAcquirerData`. The shopper reference has a minimum of three characters and should exclude PII such as name or email. The older `recurringContract` system remains backward-supported, but old and new tokenization parameters cannot be mixed in one payment request. [Raw: Tokenization parameters; Migration from old tokenization parameters; Make the initial payment]
- **Token capture and identity:** enable recurring details in Customer Area additional data to receive the relevant identifiers. In the initial `PaymentResponse.AdditionalResponse`, `tokenization.store.operationType` reports `created`, `alreadyExisting`, or `updated`; save `recurring.recurringDetailReference` / `tokenization.storedPaymentMethodId` as the token and the paired shopper reference in the backend. The separate `PaymentToken.TokenValue` is a card alias for recognition, **not** a usable later-payment token. Optional email, alias, and PAR details have separate purposes. [Raw: Enable receiving tokenization details; Make the initial payment]
- **Later charge:** authenticate a backend Checkout `POST /payments` with an API key; submit the stored-payment token as `storedPaymentMethodId` and the same `shopperReference`. The guide directs one-off, subscription, and auto top-up details to separate online-payment instructions and says to check the response for `resultCode: Authorised`. A cloud Terminal API integration may reuse its existing API key. Token management is also an online API operation requiring an API credential with API key. [Raw: Make a recurring online payment; Token management]

### Detail locators · 2026-09-15

- Raw `Make the initial payment` includes consent collection options, two `SaleToAcquirerData` encodings, an illustrative request/response, and the exact token-versus-card-alias warning.
- Raw `Cardholder consent and authentication` and `Requirements` carry the conditional SCA, integration-type, and software-version constraints.
- Raw `Make a recurring online payment` gives the API and response boundary. Its linked online token-payment instructions are navigation targets, not evidence read for this entry.
- This snapshot describes token use, not merchant collection of raw card data or a PCI DSS compliance determination; use dedicated PCI guidance for that question.

### Related · 2026-09-15

- [[adyen-tokenization]] — provider concept hub for saved payment methods and account-scope boundaries
- [[adyen-terminal-api]] — POS message architecture and Checkout API boundary
- [[adyen]] — company page

## Raw Sources

- [[raw/adyen/docs/point-of-sale/recurring-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/recurring-payments/2026-09-15|POS tokenization — Adyen Docs snapshot, 2026-09-15]]

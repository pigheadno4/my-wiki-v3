---
title: "Adyen POS shopper engagement"
type: concept
category: technology
tags: [adyen, point-of-sale, shopper-engagement, terminal-api]
---

## Definition

Adyen's shopper-engagement documentation describes use of a payment terminal to interact with customers, with examples of displaying Terms and Conditions, asking for an opinion or contact details, and printing a ticket. The 2026-09-15 captured overview says these operations often appear in advanced flows such as loyalty and routes readers to Display, Input, Print and multi-request Session guides. [[source-adyen-docs-point-of-sale-shopper-engagement]]

## Evidence boundary

The overview is navigation, not an implementation contract. It does not specify Terminal API fields, session identity or lifetime, timeouts, asynchronous outcomes, consent or handling of contact details, or merchant/device support. Payment and refund message behavior belongs to [[adyen-terminal-api]] and its operation-specific sources; a displayed or collected shopper message by itself is not evidence of a financial transaction.

## December 2026 documentation changes

> [!warning] Contradiction
> The December 27 `GetAmount` guide identifies `InputResult.Input.TextInput` as the entered amount to pass to the merchant system for validation. September’s field description named `DigitInput`. When the user selects Cancel, `InputResult.Input.TextInput` is empty. Keep this terminal interaction separate from payment authorization. [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-amount]]

## December 27, 2026 guide revisions

**Purchase display.** A virtual receipt can show the purchase before payment and stays on screen until another POS request. December adds M450 to the non-QR `virtual-receipt.xslt` instructions. For SFO1, the wiki finds conflicting model lists in both captures. The table includes SFO1 for `virtual-receipt.xslt` while the steps omit it. For auto-scroll `virtual-receipt01.xslt`, the steps include SFO1 while the table and XML comment omit it. Check the specific template before choosing a model. [[source-adyen-docs-point-of-sale-shopper-engagement-display-data-display-receipt]]

**Third-party interaction.** The October 14 wiki summary incorrectly implied that third parties must wait for the standard platform webhook. In both examples the merchant POS app starts payment. After payment finishes, the authorized third party sends Input, receives the customer’s response and sends a thank-you Display before the illustrated webhook. Check the terminal display notification’s `ReferenceID` event for readiness and reuse its `POIID`. The example does not guarantee delivery order. For a POS standby override, the wiki finds `Failure` with `Cancel` in the prose and `Failure` with `Busy` in the Input example on both dates. The exact error remains unresolved. [[source-adyen-docs-point-of-sale-shopper-engagement-third-party-interactions]]

> [!warning] Contradiction
> **Terminal API v1 input.** The September 15 `/input` response table typed `InputResult.Input.FunctionKey` and `InputResult.Input.DigitInput` as integers. The December 27 table types both as strings and still marks them optional. The November 2 wiki called this a POS-side request. Neither capture identifies the initiating application. The customer or cashier entering data is a separate role. [[source-adyen-api-explorer-terminal-api-latest-post-input]]

## Sources

- [[source-adyen-api-explorer-terminal-api-latest-post-input]] — 2026-12-27 · The 2026-12-27 Adyen Terminal API v1 POST /input reference describes terminal input commands, optional display content and input and output results.


- [[source-adyen-docs-point-of-sale-shopper-engagement-display-data]] — 2026-09-15 captured Display overview for out-of-payment terminal QR, virtual-receipt, image and idle-screen child-guide routes; request/response detail remains in child sources.


- [[source-adyen-docs-unified-commerce-shopper-engagement]] — Unified Commerce overview (2026-09-15 snapshot) naming POS-app Terminal API Input/Display as a shopper-interaction route; operation details remain in POS-specific sources.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input]] — shopper-input overview captured 2026-09-15: POS-app/terminal communication and merchant processing boundary, nine input-type child routes, and cancel/session navigation without child-guide behavior.


- [[source-adyen-docs-point-of-sale-shopper-engagement-display-data-display-image]] — 2026-09-15 Adyen Docs Device/Display image guide for Base64 file payloads, `MessageRef`/`Image` fields, replacement time and single-item `OutputResult` array.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-cancel-input]] — 2026-09-15 guide to POS Service/Abort targeting an active Device/Input request versus terminal Cancel, with distinct response checks and type-specific flags.


- [[source-adyen-docs-point-of-sale-shopper-engagement-display-data-idle-display]] — 2026-09-15 Terminal API standby-display guide for recommended MessageRef/Idle request, model-limited XHTML alternative and display-result check.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-text]] — historical Terminal API `GetText` InputRequest guide (2021-09-29 modified; 2026-09-15 capture) for shopper/staff text entry, placeholder/masking field discrepancy, merchant validation and timeout/Cancel/Busy branches; no identity, consent or payment outcome proof.


- [[source-adyen-docs-unified-commerce-terminal-interaction]] — 2026-09-15 Input/Display overview for terminal confirmation, text, menu and rating prompts plus image, QR and pre-payment purchase-overview display routes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-signature]] — 2026-09-15 Device/Input signature guide for `GetSignature`/`GetConfirmation`, two-text/model conditions, raw signature and confirmation flag, and timeout/Busy branches.


- [[source-adyen-docs-point-of-sale-shopper-engagement-create-session]] — Adyen 2026-09-15 snapshot of Terminal API Admin Begin/End shopper-flow session and per-operation waiting screen for Input, Display and Payment requests; Admin success is separate from payment outcome.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-digit]] — 2026-09-15 Terminal API Device/Input GetDigit guide for unvalidated DigitString capture, masking-field discrepancy, merchant validation and timeout/Cancel/Busy outcomes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-phone-number]] — Terminal API GetPhoneNumber input guide (2025 last-modified; 2026-09-15 capture) for prompt/default/mask fields, returned DigitInput and timeout/cancel/override outcomes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-display-data-display-qr-code]] — 2026-09-15 Adyen Docs Device/Display QR guide for URL-encoded or plain-URL values, optional header/footer, duration, response flag and index-matched `OutputResult` array.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-confirmation]] — 2026-09-15 Terminal API Device/Input GetConfirmation guide for ordered prompt/button labels, ConfirmedFlag mapping, timeout and payment-override outcomes; input success is separate from payment or legal-consent proof.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-rating]] — 2026-09-15 Adyen Docs GetRating terminal InputRequest for Device/Input fields, prompt UI, unvalidated `DigitInput`, timeout, override and Cancel response branches.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-rating-rating-single-press]] — 2026-09-15 Terminal API `GetOneKeyRating` guide for immediate one-press rating, merchant-side validation, terminal limits, and timeout/Cancel/Busy outcomes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-amount]] — 2026-12-27 · The 2026-12-27 Adyen Terminal API GetAmount guide identifies InputResult.Input.TextInput as the entered amount for merchant validation and says it is empty when the user selects Cancel.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-multi-menu]] — Terminal API multiple-answer MenuButtons input guide (2026-09-15 snapshot) for request fields, selection flags, bounds, timeout and cancellation/override outcomes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-shopper-input-menu]] — Terminal API single-answer MenuButtons input guide (2025 last-modified; 2026-09-15 capture) for option display, selection indicators and timeout/cancel/override outcomes.


- [[source-adyen-docs-point-of-sale-shopper-engagement-display-data-display-receipt]] — 2026-12-27 · The 2026-12-27 Adyen Terminal API guide covers pre-payment virtual receipts with or without a QR code on supported terminal displays using DisplayRequest.


- [[source-adyen-docs-unified-commerce-digital-receipts]] — 2026-09-15 example of terminal GetConfirmation input for an emailed-receipt choice before a separate POS payment and merchant delivery step.


- [[source-adyen-docs-point-of-sale-shopper-engagement-print-data]] — 2026-09-15 captured Device/Print Terminal API guide for out-of-payment text, QR and PNG printing, printer hardware/format limits, and `DeviceOut` result handling.


- [[source-adyen-docs-point-of-sale-shopper-engagement-third-party-interactions]] — 2026-12-27 · Adyen’s December 27, 2026 Terminal API guide covers merchant-authorized third-party non-payment Input and Display interactions on supported WebSocket-enabled payment terminals.


- [[source-adyen-docs-point-of-sale-shopper-engagement]] — Adyen website overview (2022 last-modified; 2026-09-15 capture) for shopper-interaction examples and Display, Input, Print and Session guide routes.

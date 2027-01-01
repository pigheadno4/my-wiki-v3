---
title: "Adyen Online Payments Refund"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/refund"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/refund/2026-12-27.md"
  - "adyen/docs/online-payments/refund/2026-09-15.md"
tags: [adyen, online-payments, refunds, webhooks, refund-failed, refunded-reversed]
---

## Overview

The 2026-12-27 Adyen guide covers Customer Area and Checkout API refunds after capture. Cancel an uncaptured payment or use reversal if capture status is unknown. Returning funds can take up to 40 business days depending on the payment method. For a missing refund, see the refund letter and Acquirer Reference Number (lines 23–29, 45).

## Key takeaways

For POST /payments/{paymentPspReference}/refunds, supply the original payment PSP reference, processing merchant account and amount in the authorization currency. Partial and multiple partial refunds depend on method support. Their total cannot exceed capture. GrabPay requires a refund reference (lines 47–74).

Unreferenced POST /refunds requires Adyen approval and a refund reference for every documented variant. Cards can use unencrypted or encrypted details or a saved card token. ACH Direct Debit and IBAN transfers are also covered (lines 393–423, 453–468, 498–511, 539–553, 583–595).

Subscribe to Standard webhooks. If REFUND for a referenced refund or REFUND_WITH_DATA for an unreferenced refund reports success false, review the validation reason, correct the issue if possible and resubmit. Successful validation can precede REFUND_FAILED, which Adyen usually resolves. Merchant action depends on the cause. Keep refusal details private. For REFUNDED_REVERSED, contact the shopper about bank account status before retrying (lines 35–39, 659–671, 749–765, 797–834).

> [!warning] Contradiction
> Conflict between the dated unreferenced refund tables. On 2026-09-15, all five variants left reference unmarked and the encrypted card table required paymentMethod.encryptedSecurityCode (lines 324–332, 368–377, 414–419, 453–461, 497–503). On 2026-12-27, all five require the merchant's refund reference, while the encrypted security code is unmarked and omitted from the encrypted refund example (lines 415–423, 459–468, 486–494, 506–511, 545–553, 589–595). The earlier encrypted example included the code (2026-09-15 lines 395–403). Both captures show refund references in all five examples. Unreferenced refunds still omit the original payment or order reference (2026-09-15 lines 48, 357, 403, 442, 486, 525 and 2026-12-27 lines 53, 448, 493, 534, 578, 617). For referenced refunds, the September description of reference as optional needs an exception. GrabPay required reference on 2026-09-15 (line 69) and still does on 2026-12-27 (line 74).
>
> The 2026-09-15 guide listed three Standard events and described REFUND validation (lines 32–34, 567–579). The 2026-12-27 guide adds REFUND_WITH_DATA for unreferenced refunds. Its originalReference identifies the refund request and its pspReference identifies the refund capture (lines 36–39, 403, 749–765). Applying the referenced refund mapping to every route would misidentify these transactions. Stored payment details moved from a separate entry to a saved-card option with the same required token and shopper identifiers (2026-09-15 lines 307–316, 408–419 and 2026-12-27 lines 397–407, 498–511).
>
> December adds a missing-refund lookup route and changes SDK example labels from fixed versions to ranges (2026-09-15 lines 23–27, 94–282 and 2026-12-27 lines 25–31, 99–372). Neither capture establishes when runtime behavior changed. Both describe reversed funds as returned to Adyen and back in “your account” (2026-09-15 line 659 and 2026-12-27 line 799). That wording does not establish a bank-account credit.

## Related

- [[adyen]] · [[adyen-refunds]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide explains how to return a captured online payment to a shopper through the Customer Area or the Checkout API, then determine the asynchronous result from Standard webhooks. It covers referenced, partial, and approved unreferenced refunds, validation failures, later payment-method rejection, reversed refunds, test handling, and refund authorization.

### Key takeaways · 2026-09-15

- A payment can be refunded only after capture. Before capture, cancel it; if capture status is unknown, use Adyen's reversal route. Depending on the payment method, returning funds to the shopper can take up to 40 business days.
- For a referenced API refund, send `POST /payments/{paymentPspReference}/refunds` with the original payment PSP reference, merchant account, and amount. The refund currency must match the authorization currency; a partial-refund value must be below the captured amount, and multiple partial refunds cannot cumulatively exceed that amount. Partial refunds are supported only by some payment methods.
- The request response supplies the original payment reference and a separate refund-request `pspReference`; wait for the `REFUND` webhook to learn the validation outcome. Do not treat request receipt as final refund success.
- Unreferenced refunds require prior approval from Adyen Support or an Adyen contact. This snapshot documents unreferenced routes for cards, stored payment details, ACH Direct Debit, and IBAN bank transfer.

### Asynchronous outcomes and warnings · 2026-09-15

The `REFUND` webhook reports Adyen's refund-validation result. `success: false` means validation failed and includes a reason to review before correcting and resubmitting where possible. `success: true` means validation passed and the request was sent to the card scheme; it usually succeeds, but it is not a final guarantee.

A later `REFUND_FAILED` webhook is distinct from validation failure: the payment method or card scheme can reject a refund even days after `REFUND` reported `success: true`. Structured refusal details may appear in `additionalData`; do not expose refusal-reason details to shoppers.

A `REFUNDED_REVERSED` webhook is a different outcome. For some payment methods, funds from a previously refunded payment can return to Adyen and be back in “your account” (the guide's wording), for example when the shopper's bank account is no longer valid. Contact the shopper about the bank-account status before retrying.

Refund authorization is automatic for the listed American Express, Discover, Mastercard, and Visa flows. Even when an issuer declines the refund authorization, the guide says Adyen still tries to process the refund.

> [!warning] Contradiction
> The captured [[source-adyen-api-explorer-webhooks-latest-post-refunded-reversed|REFUNDED_REVERSED API Explorer reference]] says the refunded amount was returned to “your bank account” (its raw line 7). The captured [[source-adyen-docs-online-payments-refund|online refund guide]] instead says funds have been returned to Adyen and are back in “your account” (its raw line 659). The destination wording remains source-qualified and unresolved; the event or receiver acknowledgement alone is not independent bank-credit proof.

### Detail locators · 2026-09-15

- `## Requirements` and `## Types of refunds` — integration prerequisites, required webhook event codes, Customer Area roles, capture/cancel/reversal boundary, partial-refund support, and unreferenced-refund definition (raw lines 27–48).
- `## Make a refund` — referenced endpoint, required request fields, amount/currency conditions, optional reason/reference fields, language examples with pinned SDK versions, response identifiers, and instruction to await the webhook (raw lines 50–301).
- `## Make an unreferenced refund` — approval requirement, supported route list, required fields, and examples for unencrypted/encrypted cards, stored details, ACH, and IBAN (raw lines 303–528).
- `## Test failed refunds` — test-only card setup and expected `REFUND_FAILED` event (raw lines 530–561).
- `## Webhooks for refunds` — asynchronous validation outcomes, common validation reasons, `REFUNDED_REVERSED`, later `REFUND_FAILED`, refusal fields, and shopper-disclosure warning (raw lines 563–729).
- `## Refund authorization` — automatic authorization, named card schemes, example decline causes, and continued-processing behavior (raw lines 731–751).

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-refunds]]

## Raw Sources

- [[raw/adyen/docs/online-payments/refund/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/refund/2026-09-15|2026-09-15 snapshot — referenced and unreferenced refund requests, asynchronous outcomes, and refund authorization]]

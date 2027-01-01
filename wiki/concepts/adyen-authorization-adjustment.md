---
title: "Adyen Authorization Adjustment"
type: concept
category: technology
tags: [adyen, authorization-adjustment, pre-authorization, capture, webhooks]
---

## Overview

Adyen authorization adjustment changes the reserved amount on an eligible pre-authorized payment before final capture. For the online card or Klarna paths, it applies only to supported payment methods and Merchant Category Codes, depends on issuer acceptance, and is limited to payments acquired by Adyen. Separately, an in-person Terminal API merchant starts pre-authorization at the terminal, then submits amount updates and capture directly to Adyen's backend. POS eligibility also depends on payment method, scheme, Merchant Category Code and issuer; neither documented path establishes a particular merchant's eligibility or transaction outcome.


## Card lifecycle

> [!warning] Contradiction: partial capture and amount-update eligibility
> The 2026-11-02 Checkout API v72 `POST /payments/{paymentPspReference}/amountUpdates` page says only authorised amounts not yet captured can be updated (raw line 9). The 2026-09-15 pre-authorisation guide permits an adjustment after the first partial capture when Support has enabled multiple partial captures (guide raw line 56 for Support enablement and raw lines 1032-1040 for the sequence). Keep this endpoint-level restriction and the conditional guide exception distinct; the documents do not resolve their overlap. [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-amountupdates]]


In the standard card sequence, the merchant pre-authorizes the payment, submits amount updates against the original payment PSP reference, and manually captures after the final intended adjustment. Asynchronous adjustment and capture outcomes are established through webhook events; a request response with a received state is not final outcome evidence. Synchronous card adjustment requires account enablement and successive use of the latest `adjustAuthorisationData` blob.

When Adyen Support has enabled multiple partial captures, a documented card exception permits a partial capture followed by an adjustment of the authorized amount. The issuer determines how many partial captures are possible and can flag multiple partial captures as fraud risk, causing capture failure. This exception does not make an unresolved asynchronous final capture evidence that another adjustment is safe.

## Card constraints and extension

- Each card update expresses the new total authorized amount rather than only the increment.
- Card adjustments cannot use a zero value, and the card-flow section permits at most 50 adjustments per payment; later adjustment requests are declined while capture remains possible up to the last successfully authorized amount.
- Card authorization validity depends on the card scheme. Where the scheme supports extension, request it with an amount update equal to the current authorized balance. An issuer refusal of the extension ends the initially authorized payment. China UnionPay adjustments do not extend validity. Visa and Discover support only asynchronous extension adjustments, while a Mastercard amount adjustment also extends validity.
- For normal final capture, merchants must finish all intended adjustments before starting capture and use webhook outcomes as the authoritative result; the Support-enabled multiple-partial-capture exception remains separately qualified above.

These limits and scheme-specific extension statements are documented in the card-flow section; the snapshot does not state that they apply to Klarna.

## Klarna path

Klarna is pre-authorized by default and supports only asynchronous authorization adjustment. An authorization can be adjusted while it has not been cancelled, expired or fully captured. After a partial capture, the adjusted amount cannot be below the already captured amount. Increasing the amount triggers another risk assessment or credit lookup; if that rejects the transaction, the customer must place a new order while the original authorization remains valid.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Setup.** Compared with September, the December 27 overview makes the prerequisites explicit. Enable manual capture for each pre-authorization or for the whole account, where it affects all payments. Synchronous card adjustments and multiple partial captures each require Support enablement. Omitting the latest `adjustAuthorisationData` from a synchronous adjustment switches that payment permanently to asynchronous adjustments. For asynchronous adjustments, including after fallback, wait for `AUTHORISATION_ADJUSTMENT` to confirm authorization of the final amount before capture. For synchronous card adjustment, `Authorised` in the response immediately confirms the adjusted amount. Capture itself is asynchronous in either flow. [[source-adyen-docs-online-payments-adjust-authorisation]] [[source-adyen-docs-online-payments-adjust-authorisation-adjust-with-preauth]]
>
> **Partial captures.** The December card guide still describes the multiple-partial-capture exception above. The conflict with the November 2 Checkout v72 endpoint restriction remains unresolved. [[source-adyen-docs-online-payments-adjust-authorisation-adjust-with-preauth]]
>
> **Klarna reconciliation.** Both dated guides use the original payment PSP reference in the update and capture paths. However, the adjustment table describes the initial reference as the primary merchant reference while the capture table names the initial `pspReference`. Keep those table descriptions separate and verify the reconciliation field before relying on it. [[source-adyen-docs-online-payments-adjust-authorisation-adjust-with-preauth]]

## Sources

- [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-amountupdates]] — 2026-11-02 Checkout API v72 TEST amount-update endpoint for original-payment versus update-request references, updated-total request and synchronous/received response states; see the source's partial-capture contradiction warning.


- [[source-adyen-api-explorer-payment-latest-post-adjustauthorisation]] — 2026-09-15 Classic Payment API v68 POST /adjustAuthorisation reference for new-total request, original PSP identity, received-state response and inactive/new-build migration boundary.


- [[source-adyen-docs-online-payments-classic-integrations-modify-payments-adjust-authorisation]] — 2026-09-15 snapshot of inactive Classic Payment API pre-authorisation, asynchronous/synchronous adjustment, original versus modification PSP references, total-amount updates, final capture, and validity qualifications (page metadata last modified 2020-11-11).


- [[source-adyen-docs-point-of-sale-tipping-tipping-on-receipt]] — 2026-09-15 Adyen Docs receipt-tip use case for conditional POS pre-authorization adjustment before manual capture, with overcapture alternative and card/scheme limits.


- [[source-adyen-docs-point-of-sale-pre-authorisation]] - unversioned Adyen POS guide, captured 2026-09-15, for terminal-initiated pre-authorization, backend adjustments and capture, and scheme-validity qualifications


- [[source-adyen-docs-online-payments-adjust-authorisation]] — 2026-12-27 · Adyen’s online payments overview explains pre-authorization adjustment before manual capture for eligible card, card wallet and Klarna payments.

- [[source-adyen-docs-online-payments-adjust-authorisation-adjust-with-preauth]] — 2026-12-27 · Adyen’s December 27, 2026 online payments guide covers authorization adjustment with pre-authorization and manual capture for cards and Klarna.

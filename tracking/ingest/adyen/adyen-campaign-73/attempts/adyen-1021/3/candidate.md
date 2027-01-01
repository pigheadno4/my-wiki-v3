---
title: "Card Component"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/web-component/2026-09-15.md"
tags: [adyen, cards, web-components, sessions-flow, advanced-flow, tokenization]
---

## Overview

The December 27, 2026 Adyen Card Component guide covers existing Sessions and Advanced Web Components integrations. Add cards in Customer Area first. Basic card acceptance needs no extra card-specific API fields. Sessions is the default from Components v5.0.0. Specific features can require additional parameters (lines 19–56).

## Key takeaways

Mount new Card(checkout) from v6.0.0 or use checkout.create('card') through v5.x. Field readiness and valid submission do not establish authorization (lines 58–128, 178–180).

Optional disclaimers support one link below the card fields through v6.45.2 and multiple links above the payment button from v6.46.0. Use valid HTTPS destinations (lines 163–168).

Address lookup requires an external API and full required billing address. Lookup starts at v5.45.0 and two-request selection at v5.54.0. The callback examples contain invalid assignments and an undefined mappedData reference (lines 188–309).

For separate forms, set splitCardFundingSources to true on Sessions POST /sessions or Advanced POST /paymentMethods. Mount matching returned funding sources. In Sweden, label forms clearly and show debit first (lines 319–397).

Adyen strongly recommends explicit shopper permission for future recurring payments. Selecting the storage checkbox alone does not confirm token creation. The recurring.token.created webhook reports creation when it occurs. The Advanced stored-card mount example remains malformed (lines 399–403, 751–757, 1096–1100, 1525–1555).

Before live acceptance, test with test cards, add the desired cards in live Customer Area, assess PCI DSS compliance and submit SAQ A (lines 2741–2753).

> [!warning] Contradiction
> Conflict with the historical summary’s suggestion that the Sessions checkbox replaces the token request and creation webhook for Checkout API v69 or earlier. Both 2026-09-15 lines 405–428, 720–726 and 2026-12-27 lines 409–432, 751–757 describe token creation and instruct merchants using those API versions to show the shopper a storage-choice checkbox with enableStoreDetails. Selecting the checkbox alone does not confirm token creation. The recurring.token.created webhook reports creation when it occurs. In both captures, enableStoreDetails defaults to false and the Advanced flow directs merchants to set it to true when creating a card token (2026-09-15 lines 139, 1037–1041 and 2026-12-27 lines 141, 1096–1100).
>
> On 2026-09-15, lines 161–164 described a disclaimer using %{linkText} and a link opening in a new tab without distinguishing Web versions. On 2026-12-27, lines 163–168 specify one link below the card fields using %{linkText} for v6.45.2 or earlier and support multiple links above the payment button from v6.46.0. In the newer branch, placeholder order determines the matching link text and destination. December explicitly requires valid HTTPS URLs. September’s simpler description cannot establish a single-link limit for newer versions.
>
> The 2026-09-15 Sessions token creation examples mixed askForConsent and enabled (lines 414–428, 452–461, 637–649, 703–713). The 2026-12-27 examples consistently illustrate askForConsent (lines 418–432, 463–471, 667–679, 735–744). The revised server-library examples do not establish a mandatory consent mode, removal of enabled or a new minimum SDK version.
>
> The basic card-field guidance and Advanced stored-card lookup and submission instructions remain unchanged (2026-09-15 lines 49–54, 1436–1466 and 2026-12-27 lines 51–56, 1525–1555). The stored-card mount syntax remains malformed at lines 1461 and 1550 respectively. Both guides retain standard tokenization parameters for subsequent payments (2026-09-15 lines 1497–1526, 1858–1886, 2210–2238 and 2026-12-27 lines 1586–1615, 1977–2005, 2359–2387). Token creation alone provides no evidence of a successful subsequent payment.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Card Component guide, last modified in 2022 and captured 2026-09-15, describes adding a card form to an **existing Web Components integration**. It branches by server-side Sessions versus Advanced flow and by Web Component version. It is a card-specific source under [[adyen-online-payments]], not a complete payment, 3DS, PCI or live-enablement implementation.

### Key takeaways · 2026-09-15

- Both flow tabs require a prior Web Components integration of the selected flow and cards added in Customer Area. The guide says no extra API fields are needed merely for cards: Sessions generally uses `/sessions` with Components v5.0.0 or later, while `/payments` is for the additional Advanced use cases. Specific features have their own parameters.
- Web Components v6 imports `AdyenCheckout` and `Card` and constructs `new Card(checkout, ...)`; v5.x.x or earlier uses `checkout.create('card', ...)`. Mounting renders the form. Optional fields and events are version- and condition-dependent: holder name must be shown before it can be required; partial billing address depends on `billingAddressRequired`; address lookup (v5.45.0+) requires full billing address and an external API. `onConfigSuccess` means card fields are ready, whereas `onSubmit` concerns valid client input and is not payment authorization.
- Brand recognition attempts to render an icon and CVC form; co-badged cards have a shopper brand-choice path. Separate debit/credit forms depend on `splitCardFundingSources: true` in **Sessions `/sessions`** or **Advanced `/paymentMethods`**, plus returned `fundingSource` objects. The source specifically calls for debit-first, clearly labeled presentation when accepting payments in Sweden; that is dated source guidance, not a current legal determination.
- Card tokenization covers one-click, subscription and unscheduled card-on-file examples. The page strongly recommends explicit shopper permission for future recurring payments. Sessions examples use `/sessions` and a token-created webhook; Checkout API v69 or earlier instead uses the `enableStoreDetails` checkbox. Advanced token creation uses `/payments` plus the checkbox and receives `recurring.token.created` with `storedPaymentMethodId`. Advanced stored-card display uses the checkout instance's stored methods and valid `onSubmit` state sent to the server. The examples are test-environment illustrations, not token creation or payment success evidence.
- Before live card payments, the page calls for test cards, adding wanted cards in live Customer Area, assessing PCI DSS compliance and submitting the required SAQ A. For v5.20.0+ JSON Web Encryption card fields it requires a secure local or HTTPS test context in allowed origins. A rendered form, valid field, created session, token request or example API call does not prove 3DS authentication, authorization, capture or settlement.

### Source-specific cautions · 2026-09-15

- The Advanced stored-card mount example contains `});.mount('#stored-card');` (raw line 1461), which is malformed as shown. Address-lookup examples also use assignment syntax inside object literals and the two-request selection example resolves `mappedData` without defining it in the snippet (raw lines 225–303). Treat these as illustrative locators requiring implementation verification.
- The Advanced token-creation examples use test-only `test_` encrypted-card placeholders and mixed language-library versions; they do not show safe handling of real card data. The page does not specify a 3DS challenge or server-side result/webhook outcome procedure for an actual card payment.

### Detail locators · 2026-09-15

- [[raw/adyen/docs/payment-methods/cards/web-component/2026-09-15|Pinned raw]], lines 15–54: purpose, flow prerequisites, v6 import and card API-field distinction.
- Same raw, lines 56–185: versioned construction, optional configuration and event table; lines 187–305 cover external address-lookup callbacks and field mapping.
- Same raw, lines 307–393: brand/co-badged display and flow-specific debit/credit splitting.
- Same raw, lines 395–1032: recurring consent, Sessions token and one-click examples, and Checkout API v69-or-earlier checkbox note.
- Same raw, lines 1033–1499: Advanced token-creation examples, token webhook, stored-card lookup and onSubmit handoff; lines 1501–2560 contain Advanced one-click, subscription and unscheduled examples.
- Same raw, lines 2562–2574: test-only card values, secure-context/JWE condition and live PCI/SAQ A checklist.

### Related · 2026-09-15

- [[adyen-tokenization]] — token lifecycle and stored-payment-method context.
- [[adyen-card-recognition]] — brand/BIN and choice context.
- [[adyen-pci-dss-compliance]] — compliance guidance beyond this page's checklist.

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/web-component/2026-09-15|Card Component]]

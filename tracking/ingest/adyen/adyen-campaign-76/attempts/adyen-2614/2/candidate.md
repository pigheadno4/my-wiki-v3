---
title: "Adyen Checkout API POST /forward (captured v72)"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/forward"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/forward/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/forward/2026-09-15.md"
tags: [adyen, checkout-api, tokenization, forwarding]
---

## Overview

The 2026-12-27 Checkout API Explorer describes POST /forward on the v72 test server. The merchant asks Adyen to forward stored card details or network tokens to a specified third-party API and return its reply (lines 5–10).

## Key takeaways

The request table requires baseUrl, merchantAccount, request, request.body and request.httpMethod. Adyen replaces placeholders in the string body. For network-token forwarding, include a condition selecting fields according to token availability. Optional request.credentials authenticates with the third party (lines 26–27, 49–54).

Supply shopperReference unless forwarding a PAN with options.tokenize false, the default. Use a unique, case-sensitive shopper reference of at least three characters without personal information. The merchant receives storedPaymentMethodId in a webhook after creating the token. This optional identifier selects the token to forward (lines 55–56).

Include options.networkTxReferencePaths or options.transactionLinkIdPaths only when options.tokenize is true. In test only, options.dryRun true returns a copy of Adyen’s outgoing request with sensitive information masked in the response. Collect raw card data only with full PCI compliance (lines 29–37, 47).

A 200 confirms forwarding request success. The required response object describes the third party’s reply. Optional networkToken.swapped distinguishes network-token use from PAN fallback. Returning the optional Real Time Account Updater result is in pilot. A 200 alone does not establish payment authorization or settlement (lines 78–96).

> [!warning] Contradiction
> Conflict between the dated shopperReference requirements. On 2026-09-15, line 55 marked shopperReference required without exception, as the earlier wiki stated. On 2026-12-27, line 55 marks it No but requires it in the description unless the merchant forwards a PAN with options.tokenize false, now explicitly identified as the default. Applying the earlier wiki’s unconditional requirement to December would overstate the contract. The shopper identification, length, case and privacy rules remain unchanged.
>
> The earlier wiki’s summary of the 2026-09-15 capture at wiki line 20 described a masked request copy too broadly. Both 2026-09-15 line 31 and 2026-12-27 line 31 specify that setting options.dryRun to true in test returns a copy of Adyen’s outgoing third-party request and masks sensitive information in the response. This corrects the wiki’s wording. The documented behavior did not change.
>
> On 2026-09-15, lines 35–37 described options.networkTxReferencePaths and options.transactionLinkIdPaths for PAN forwarding with tokenization enabled. On 2026-12-27, lines 35–37 explicitly restrict inclusion to options.tokenize true and omit the PAN qualifier. Both arrays remain optional. The omission does not establish support for additional forwarding modes. Lines 30 and 36 in each capture rephrase the account-update check and tokenization controls without changing their stated purposes.
>
> The 2026-09-15 response table at lines 83–92 lacked the optional accountUpdate and networkToken objects and their optional result and swapped fields documented on 2026-12-27 at lines 83–96. Returning the Real Time Account Updater result is in pilot and not widely available. A true swapped value reports network-token substitution and false reports PAN fallback. These additions do not date a runtime rollout.
>
> Both captures retain the v72 test server, the card request example, the required third-party response object and the same response example (2026-09-15 lines 5–10, 58–111 and 2026-12-27 lines 5–10, 58–115). Neither example establishes a payment outcome.

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] Checkout API Explorer reference describes `POST /forward`, which sends stored card details or network tokens to a merchant-specified third-party API and returns the response received from that third party. The listed server is `https://checkout-test.adyen.com/v72`; the `latest` URL does not establish a newer or current version. See [[adyen-tokenization]] and the broader [[source-adyen-docs-online-payments-tokenization-forward-payment-details|forwarding guide]] for setup and eligibility.

### Key takeaways · 2026-09-15

- The request table marks `baseUrl`, `merchantAccount`, `request`, and `shopperReference` required. The nested `request.body` and `request.httpMethod` are marked required; the body uses placeholders that Adyen replaces with payment details before calling the third party. The `shopperReference` description requires at least three characters, is case-sensitive, and excludes personally identifiable information.
- `storedPaymentMethodId` is optional in this request schema; the page also exposes optional `paymentMethod` card details and `options.tokenize`. Network-token options and conditional placeholders have their own descriptions in the raw table. Do not infer that the optional token ID is required for every forwarding mode. Collection of a raw card number is qualified by full PCI compliance.
- `options.dryRun` is test-only and returns a masked copy of Adyen's third-party request. The page's card-forwarding JSON is an example, not a universal required-property list.
- `200 Success` states that the forward request succeeded and includes a `response` object for what Adyen received from the third party, including optional body, headers, and HTTP status. The example third-party body has a `success` value, but neither that example nor Adyen's `200` establishes a third-party payment authorization or settlement. No failure-response table appears in this capture.

### Detail locators · 2026-09-15

- Purpose, test server, idempotency header: raw lines 5–17.
- Request body, forwarding options, network token and placeholder conditions: raw lines 20–56; card example: lines 58–77.
- `200` response fields and third-party example: raw lines 78–111.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/forward/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/forward/2026-09-15|Checkout API Explorer POST /forward capture]]

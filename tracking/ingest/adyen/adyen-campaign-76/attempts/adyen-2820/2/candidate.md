---
title: "Adyen Management API v3: request a merchant payment method"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/merchants/(merchantId)/paymentMethodSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/paymentMethodSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/paymentMethodSettings/2026-11-05.md"
tags: [adyen, management-api, payment-methods, merchant-account]
---

## Overview

The 2026-12-27 Management API v3 TEST reference documents POST /merchants/{merchantId}/paymentMethodSettings. The caller requests a new payment method for the merchant account identified by the required path parameter. The API credential needs Management API—Payment methods read and write. The required request property `type` identifies the method for setup. Additional details depend on the method (lines 5–22, 25–28, 206).

## Key takeaways

Optional method objects can have required children. Platform models require `businessLineId`. Supply `shopperInteraction` when the account lacks a sales channel or `type` is `alipay`. It overrides the account default (lines 50–56, 185).

The wiki identifies conflicting JCB instructions. The parent exempts merchants outside Japan, but `jcb.midNumber` requires ten digits in Canada, Australia and New Zealand for `gatewayContract` or `paymentDesignatorContract`. Japan requires a 14-digit MID, `reuseMidNumber=true` and `serviceLevel` (lines 117–120). Server enforcement is unclear.

For `accel`, `nyce`, `pulse` and `star`, Adyen recommends omitting `processingType` to configure all transaction types (lines 28–29, 145–146, 174–175, 191–192). Transaction descriptions cannot be configured in TEST (lines 30, 157, 215).

A 200 body requires `id`. Adyen sets `allowed` true after merchant screening. `enabled` and `verificationStatus` separately describe the method. All three are optional. A 204 has no content. Success alone establishes neither activation nor payment execution (lines 258–259, 277, 337, 350, 458, 474–475).

> [!warning] Contradiction
> Conflict between the 2026-11-05 and 2026-12-27 request tables concerns `processingType` under `accel`, `nyce`, `pulse` and `star`. November marked it required within each object (lines 28–29, 143–144, 164–165, 181–182). December marks it optional and recommends omission for setup covering all transaction types (lines 28–29, 145–146, 174–175, 191–192). The values remain `pos`, `billpay` and `ecom`. The 200 response retains optional `processingType` and adds optional `networkProcessingMode` for those four methods. With `auth`, manual capture is required if automatic capture is not configured for the transaction. With `sale`, capture occurs automatically with authorization (November lines 255–257, 377–379, 398–400, 415–417 and December lines 264–267, 389–392, 419–422, 437–440).
>
> December adds optional `boncard`, `paybybank_plaid_ca` and `pix` request and response objects. Boncard requires a 6–10-character alphanumeric terminal ID within the request object. The Canadian Plaid request allows a Base64 logo up to 150 kB and retains the TEST restriction on transaction descriptions. Both Pix request flags default to false (November lines 52–54, 148–153, 161–164, 280–285, 382–387, 395–398 and December lines 52–56, 150–160, 168–174, 290–297, 395–405, 413–419). December omits the formerly optional `valuelink.terminalId` from both tables. This does not establish runtime rejection (November lines 197–202, 431–436 and December lines 207–211, 454–458). Afterpay support email guidance and the seven-digit EBT FNA description are more specific (November lines 36–38, 85–86, 262–264, 315–316 and December lines 36–38, 87–88, 272–274, 327–328).
>
> The wiki’s 2026-11-06 summary and its route described setup too broadly as requesting by variant. Both captures call the required `type` a variant, but the operation requests merchant configuration. Neither establishes that every transaction variant is a valid setup choice (2026-11-05 lines 5–8, 196 and 2026-12-27 lines 5–8, 206).
>
> The wiki also identifies an unresolved conflict in both captures. The JCB parent exempts merchants outside Japan, while the child row requires a ten-digit MID in Canada, Australia and New Zealand for `gatewayContract` or `paymentDesignatorContract`. Japan separately requires a 14-digit MID, `reuseMidNumber=true` and `serviceLevel`. Neither capture resolves enforcement outside Japan (November lines 115–118 and December lines 117–120).
>
> The TEST v3 server, credential role, sales-channel conditions, success and error codes, and Visa and partner-model Swish examples remain unchanged (November lines 10–22, 175, 216–250, 452–608 and December lines 10–22, 185, 225–259, 474–630). These documentation changes establish neither a rollout date nor live eligibility.

## Related

- [[adyen]] · [[adyen-payment-method-variants]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

This 2026-11-05-captured Management API v3 TEST reference defines `POST /merchants/{merchantId}/paymentMethodSettings` to request adding a payment method to the merchant account in the required `merchantId` path. The API credential needs `Management API—Payment methods read and write`. The request's required `type` is a payment method variant; see [[adyen-payment-method-variants]] and [[adyen-api-access]].

### Key takeaways · 2026-11-05

- The request body requires `type`. Its many method-specific parent objects are marked optional in the table, while nested fields can be required when the relevant object is supplied, and some prose imposes type, contract, or region conditions. For example, `businessLineId` is required for a platform model; `shopperInteraction` is required if the merchant has no sales channel or `type` is `alipay`. Read the exact method row before constructing a request.
- Optional `countries` and `currencies` default to all supported by the chosen method. Optional `storeIds` scopes configuration to stores. Method-specific defaults and limits vary: Apple Pay `domains` has a 99-domain request maximum; PayPal `directCapture` defaults to true and, when true, overrides merchant capture settings. Transaction-description settings cannot be configured in TEST.
- A 200 response requires resource `id` and may include `allowed`, `enabled`, `verificationStatus`, and `associatedPaymentMethods`. Adyen sets `allowed=true` after screening; `enabled` separately reports enablement; `verificationStatus` can be `valid`, `pending`, `invalid`, or `rejected`. The endpoint also documents 204 with no content. A successful request or returned ID does not itself establish screening approval, enablement, verification, transaction authorization, capture, or settlement.
- Documented failures are 400, 401, 403, 422, 429 and 500. The snapshot specifies no idempotency, propagation timing, deletion/reversal, or live-server behavior. The Visa and partner-model examples illustrate request and response shapes, not general eligibility.

### Detail locators · 2026-11-05

- Purpose, role, TEST v3 server and merchant path: raw lines 5–22.
- Request fields and method-specific/conditional requirements: raw lines 25–214; illustrative requests: lines 216–246.
- 200 response states, associated transitions and ID: raw lines 247–449; 204 and errors: lines 452–572.
- Illustrative 200 responses: raw lines 574–608.

### Related · 2026-11-05

- [[adyen-payment-method-variants]] — variant identity and configuration scope.
- [[adyen-api-access]] — credential permissions.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/paymentMethodSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/paymentMethodSettings/2026-11-05|POST merchant paymentMethodSettings, captured 2026-11-05]]

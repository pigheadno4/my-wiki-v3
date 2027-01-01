---
title: "PayPal Alternative Payment Methods (APMs)"
type: concept
category: technology
tags: [paypal, apm, bank-redirect, local-payment-methods, apple-pay, google-pay, ideal, bancontact, trustly, pay-upon-invoice]
---

## PayPal Alternative Payment Methods (APMs)

Non-card, non-PayPal-wallet payment options that PayPal supports for checkout. Covers bank redirects, digital wallets, vouchers, and deferred payments — enabling local payment preferences across Europe and beyond.

## APM Summary Table

This table covers selected methods. For integration and eligibility details, see the December 2026 payment method guides below. Check the guide for your integration before choosing a capture or fulfillment flow.

| APM | Type | Flow | Countries | Notable |
| --- | --- | --- | --- | --- |
| Apple Pay | push | direct | Multi-country | 180-day refund |
| Google Pay | push | direct | Multi-country | 180-day refund |
| Bancontact | bank redirect | redirect | Belgium | Popular in BE |
| BLIK | push payment, listed as bank redirect in the comparison table | redirect | Poland | PLN only. The December guides disagree on refunds. |
| eps | bank redirect | redirect | Austria | EUR only |
| iDEAL | bank redirect | redirect | Netherlands | 0.01 EUR min; used by >50% of NL online shoppers |
| MyBank | bank redirect | redirect | Italy | EUR only |
| Przelewy24 | bank redirect | redirect | Poland | PLN + EUR |
| Trustly | bank redirect | redirect | 12 European countries | **365-day refund window** |
| Multibanco | voucher | redirect | Portugal | No minimum; **no refunds** |
| Pay upon Invoice | deferred | direct | Germany | 5 EUR min; pay after delivery |

## Limited-release installment methods

The January 1, 2027 guides describe separate integrations through PayPal. Confirm account access for each method. For capture failures the [[source-paypal-portal-klarna-track-payment-status|Klarna]] and [[source-paypal-portal-zip-track-payment-status|Zip]] guides list `PAYMENT.CAPTURE.DENIED`. The [[source-paypal-portal-afterpay-orders-api|Afterpay guide]] uses `PAYMENT.CAPTURE.DECLINED`.

- [[paypal-klarna|Klarna]] — The buyer chooses a Klarna payment option. Both authorization flows leave a separate capture step. [[source-paypal-portal-klarna-overview|Overview]]
- [[paypal-afterpay|Afterpay]] — Use `CAPTURE` intent. PayPal captures on approval, with the capture webhook providing the result. [[source-paypal-portal-afterpay|Overview]]
- [[paypal-zip|Zip]] — PayPal captures the full payment on approval. Settlement to the merchant’s PayPal account can take three business days. [[source-paypal-portal-zip-overview|Overview]]

Refund periods also differ. The [[source-paypal-portal-klarna-overview|Klarna guide]] allows up to 365 days. The [[source-paypal-portal-afterpay|Afterpay guide]] allows 120 days from capture. The [[source-paypal-portal-zip-manage-refunds|Zip guide]] states no time limit after capture.

## Payment Flow Types

- **Direct** — The buyer selects the method at checkout without a redirect. For Pay Upon Invoice, checkout can finish before capture is confirmed. The buyer pays Ratepay later by bank transfer.
- **Redirect** — The buyer goes to the payment provider to authorize a payment or obtain payment instructions. The buyer may never return to the merchant. A return alone does not confirm payment.
- **Offline payment** — The buyer can receive a code or voucher and pay later in person. Issuing a voucher does not confirm payment. Check the method guide for capture confirmation before fulfillment.

## v6 Sample Completion Boundary

The `default-branch@b5f2df2` v6 sample catalog contains 46 local-method implementations. Most newer examples pass `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and retrieve the resulting order, while Bancontact, BLIK, EPS, iDEAL, P24, and SEPA explicitly capture in `onApprove`.

> [!warning] Contradiction - shared sample guidance
> The repository's shared local-method README describes auto-completion as universal, but those six retained implementations use explicit capture. Determine completion behavior from the exact method implementation and current product documentation rather than applying one repository-wide rule.

## Sample Presentation Update at `bb23e7c`

All 46 local-method HTML implementations switch `presentationMode` from `popup` to `auto` in the September 17, 2026 sample commit. Completion behavior remains method-specific: the six explicit-capture paths above are unchanged. `auto` requests SDK-selected presentation; it does not prove a particular browser experience or merchant availability. Source: [[source-github-v6-web-sdk-sample-integration]].

> [!warning] Contradiction - sample presentation guidance
> The unchanged shared README and some inline comments still describe popup presentation, while the current implementations request `auto`. Separately, the collected React 10.5.0 LPM wrapper contract below is popup-only; do not copy the HTML option into that typed React API without matching package evidence.

The new ACH Wallet sample is documented separately in [[paypal-ach]]; it is not one of these 46 local-method changes.

## Expanded HTML Samples at `c4333b4`

The October 30, 2026 sample commit (full additive ingest November 3) adds 24 HTML/JavaScript local-method examples, taking the retained implementation catalog from 46 to 70. New examples include Airtel Kenya/Tanzania, Bre-B, CoDi, DiMo, HaloPesa, Mercado Pago, Mixx by Yas, Naver Pay, Nequi, Nigeria Banks, NuPay, OPay, PagoEfectivo, Payattitude, PesaLink, PicPay, PromptPay QR, PSE, QRPH, ShopeePay, SPEI, TrueMoney and VietQR. Countries/currencies in these examples are sandbox inputs, not general availability or merchant-enablement evidence.

All 24 mount SDK name/email fields, check method/currency eligibility, validate, request `presentationMode: "auto"`, and create an order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Extra merchant-collected values go in the promise resolving to session-start data, not in the sample's order-create JSON: phone for Airtel Kenya, Payattitude, ShopeePay and TrueMoney; tax information for Mercado Pago; phone plus tax information for NuPay; phone plus identification for PagoEfectivo; identification/phone/billing address for Nequi; the same plus BIC for PSE. These are exact sample contracts, not exhaustive production requirements. The six historical explicit-capture paths remain unchanged.

> [!warning] Contradiction - expanded sample guidance and payment status
> The shared README still describes popup presentation and name-only validation, while new code uses `auto`, name/email fields and method-specific extra data. All 24 approval handlers retrieve the order but display success without checking returned payment status; even retrieval failure is labeled "Transaction successful". These labels do not prove settlement. HaloPesa, Mixx by Yas and VietQR enlarge demo carts; their minimum-amount comments are not verified current product rules. Earlier completion/presentation warnings remain valid. See [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

No React, server or dependency manifest changes occur in this boundary; do not infer new typed/React LPM support or a loader-package release from these HTML examples.

## Callback Migration at `a8cdccf`

The December 19 direct v6 sample moves 70 local-method HTML examples to session-level `createOrder` callbacks and `start()` without the previously explicit order promise. Methods with extra data commonly validate synchronously before launch and re-read the inputs in the callback when creating the order. This preserves browser transient activation; it does not establish new methods, new server constraints, or successful payment completion. Preserve method-specific validation and verify final settlement server-side. See [[source-github-v6-web-sdk-sample-integration]].

## Nequi and PSE Address Validation at `8c60d0d`

The November 11, 2026 sample commit makes Address Line 2 nonempty in the Nequi and PSE HTML checkout examples. Both trim the input and stop before SDK validation, order creation, or session start if it is blank. The prior `c4333b4` examples already forwarded the field in session data but did not enforce this check. This is browser-side sample validation, not new Orders API enforcement, a hosted SDK change, or a general rule for other local methods. See [[source-github-v6-web-sdk-sample-integration]].

## v6 Core Type Surface

`@paypal/paypal-js@11.0.0` adds `/sdk-v6` TypeScript contracts for 50 local-payment components. `createInstance({ components })` accepts package names such as `ideal-payments`, `bancontact-payments`, `blik-payments`, `pix-international-payments`, `wechatpay-payments`, and `sepa-payments`, and narrows the returned instance to the session-creation methods actually requested.

An LPM session accepts presentation options plus a separate promise resolving to `orderId` and any merchant-collected phone, billing-address, tax, expiry-date, birth-date, or installment fields required by that method. The declared billing address requires both `addressLine2` and `adminArea2`. These declarations prove compile-time integration contracts only: they do not establish that all 50 methods are enabled for a merchant, available in every country, or implemented by this loader package at runtime.

## React 10.5.0 LPM Integration

`@paypal/react-paypal-js@10.5.0` adds wrappers and hooks for the 50 registry entries through the existing `/sdk-v6` export. This is a React-layer addition; core LPM types already existed in `@paypal/paypal-js@11.0.0`. Named all-in-one buttons, named hooks with field/session providers and standalone buttons, and the generic `LPMOneTimePaymentButton` share `PayPalProvider` and its SDK instance. LPM presentation is typed as `popup` only. Source: [[source-github-paypal-js]].

Keep three boundaries separate: load the method's component, check eligibility for the checkout context, and then create/start its session. The retained iDEAL and BLIK stories gate rendering using `useEligibleMethods()` with EUR/NL and PLN/PL sandbox examples. Registry presence or `testBuyerCountry` is not merchant enablement. Rendered name/email fields accept initial values; phone, billing address, and other method-specific `sessionFields` are instead merged into the promise passed as the second `start()` argument.

The hook exposes `handleValidate()`, but its click handler does not explicitly call it. `isPending` represents SDK initialization, not transaction-level duplicate-submit protection. Example capture helpers do not validate HTTP or final capture status, so their success display is not settlement evidence. The existing method-specific completion distinctions above remain in force. See [[changelog-github-paypal-js]] for the release boundary and [[source-github-paypal-js]] for React snippets.

## React 10.5.1 Session-Field Alignment

The September 23, 2026 patch changes which component props the shared LPM hook selects for the payment-data promise passed to `session.start()`. Klarna now selects `phone` and `billingAddress`; Afterpay selects `billingAddress`; OXXO selects `expiryDate`; Boleto selects `billingAddress`, `taxInfo`, and `expiryDate`; Scalapay, Dragonpay, Indomaret, and Alfamart select `phone`. Pix International now selects only `taxInfo`, while Kredivo and Bancomat Pay select only `phone`. These are changes from React 10.5.0, not new payment methods or merchant-eligibility guarantees. Source and complete before/after table: [[source-github-paypal-js]]; history: [[changelog-github-paypal-js]].

The unchanged hook skips undefined values and merges selected values after the `createOrder()` result. It does not validate that every selected field is supplied, and removing a field from this list is not a general sanitizer of callback results. The 50 generated/reworked Storybook wrappers explicitly check eligibility, use `popup`, and map registry names to funding-source identifiers; their sample values do not establish production requirements.

> [!warning] Contradiction - Pix README versus React 10.5.1 forwarding
> The retained React README still passes Pix phone, billing address, and tax information. In 10.5.1 only `taxInfo` is selected from props for the second `session.start()` argument. Do not infer phone/address forwarding from that older example, or infer that these fields can never reach the SDK through another route. The README has no upstream change in this comparison; the version-specific registry and hook establish this narrow forwarding behavior. The same warning is recorded in [[source-github-paypal-js]].

## Swish (Sweden) — Added Nov 2025

> [!info] Not in APM overview table
> The APM overview page (last updated Jul 2025) does not include Swish. Added November 2025.

- Sweden/SEK; **push payment** (not bank redirect); instant auto-capture
- **0.01 SEK minimum, ~1 trillion SEK maximum** (largest of all APMs)
- **Refunds up to 13 months** for [[source-paypal-apm-swish|Swish]]. The [[source-paypal-portal-zip-manage-refunds|Zip refund guide]] specifies no time limit for Zip.
- Two buyer flows: QR code (desktop) + mobile app switch
- **Two integration patterns** (unique to Swish): PayPal-hosted (redirect to `payer-action`) vs Merchant-hosted (display `qr_details.qr_image` on own page)
- Orders API: requires `payer` object (email, name, phone) — unique among all APMs; supports both auto and manual capture; mobile app switch uses `swish://` URL scheme; seller protection eligible

## Crypto (Pay with Crypto) — Added Jan 2026

> [!info] Not in APM overview table
> The APM overview page (last updated Jul 2025) lists 11 APMs. Crypto was added Jan 2026 and is not yet reflected in that table.

- **US merchants only, global buyers** — opposite geography from bank redirect APMs
- **~100 cryptocurrencies** (BTC, ETH, SOL, PYUSD, DOGE, etc.); buyers don't need a PayPal account
- **Auto-settlement in local currency** — PayPal converts crypto; refunds in PYUSD stablecoin
- **0.01 USD minimum**; capture-only; no recurring, chargebacks, vaulting, or multi-seller
- Two buyer flows: self-custody wallet (Metamask) or exchange account (Coinbase)
- Orders V2 API only; Create Order uses `payment_source.crypto` with `country_code: US`, buyer name, `experience_context`; `cancel_url` also handles errors (error codes as query params)

## APM-Specific Restrictions

### Pay upon Invoice / Rechnungskauf mit Ratepay (Germany)

- Germany only (both buyer and merchant); **deferred payment** (BNPL); PayPal partners with Ratepay
- **5 EUR min, 2,500 EUR max**; 180-day refunds
- The merchant receives funding immediately after successful checkout. The buyer pays Ratepay by bank transfer. The [[source-paypal-portal-platforms-checkout-apm-pay-upon-invoice|December 26 platforms guide]] retains 30 days for SMEs and for orders placed before the November 20, 2026 cutover. From that date, large enterprises can continue offering the product only with a 14-day term arranged with PayPal and reflected in their buyer communications.
- B2C only. The [[source-paypal-portal-pay-upon-invoice|December merchant guide]] requires approval, acceptance of the terms and shipment within seven days of the transaction. PayPal requests a valid VAT ID and must collect additional VAT on its fees as applicable without one. The platforms guide specifies seven calendar days for simplified integrations.
- **Digital/virtual goods prohibited**
- Collect the buyer’s birth date and the buyer information required by the integration. The December merchant integration lists the shipping name and address as optional.
- Send tracking on shipment with `notify_buyer` set to `false`. Retain proof of shipment and delivery for at least 180 days from order placement. Respond to disputes with evidence within 10 business days.
- Error handling: must display Ratepay-specific error if risk declined (not generic error)
- For the [[source-paypal-portal-pay-upon-invoice-integrate|December 2026 merchant integration]], distinguish `PENDING_APPROVAL` at checkout from successful capture. Confirm successful capture before fulfillment through the `PAYMENT.CAPTURE.COMPLETED` webhook. If the webhook is missed, use Show order details within API rate limits and check that both the order and its capture are `COMPLETED`. The guide identifies `PAYMENT.CAPTURE.DENIED` and `CHECKOUT.PAYMENT-APPROVAL.REVERSED` as failure events.
- Only `PHYSICAL_GOODS` qualify. Integrate FraudNet and present the required English or German legal text through the PUI Legal Component or by displaying the supplied text directly. The successful Create order example returns `PENDING_APPROVAL`. After successful capture, use Show order details to retrieve `payment_reference` and `deposit_bank_details` for the transaction and include them on the buyer’s invoice. See also the [[source-paypal-apm-pay-upon-invoice|earlier Pay Upon Invoice integration]].
- The [[source-paypal-portal-platforms-checkout-apm|platforms guide]] covers `CHECKOUT.ORDER.APPROVED` for recovering unfinished payments. The [[source-paypal-portal-v5-checkout-uncaptured-payments|Checkout v5 guide]] describes `CHECKOUT.PAYMENT-APPROVAL.REVERSED` for missed captures across payment methods, including iDEAL.
- The [[source-paypal-portal-pay-upon-invoice-fraudnet|December FraudNet guide]] requires `s` and `f` in both the JavaScript and fallback snippets. Send the session identifier `f` as `PAYPAL-CLIENT-METADATA-ID` when creating the order. Check the script’s `fncls` value against the JSON parameter tag.

### Google Pay

- 36 countries/22 currencies — same as Apple Pay (both add Greece vs standard 35-country list)
- Works on **all major browsers** (Chrome, Firefox, Safari, Edge) — unlike Apple Pay
- One-time payments only; Japan: must override `allowedAuthMethods = ['PAN_ONLY']` (TPAN unsupported)
- Dual SDK: PayPal (`components=googlepay`) + Google Pay (`pay.google.com/gp/p/js/pay.js`)
- Two touchpoints: `paypal.Googlepay().config()` (eligibility) and `paypal.Googlepay().confirmOrder()`
- 3DS: `PAYER_ACTION_REQUIRED` → `initiatePayerAction()` → check `liability_shift`

### Trustly (12 European countries)

- AT, DE, DK, EE, ES, FI, GB, LT, LV, NL, NO, SE — broadest European bank redirect coverage
- **EUR, DKK, SEK, GBP, NOK** (5 currencies — most of any bank redirect APM)
- 0.01 EUR minimum; **365-day refund window**
- **Non-instant**: up to 7 days settlement; merchant receives PENDING webhook → completion webhook → ships goods
- Merchant exclusions: RU, BR, **BE, CZ, PL, SK, SI** (no Japan exclusion unlike other APMs)
- JS SDK: name-only fields; `onApprove` does NOT capture (already auto-captured); non-instant webhook pattern (PENDING → 7 days → COMPLETED); currency must match country
- Orders API: name + optional email; `cancel_url` is "placeholder for now"; DENIED webhook description mentions Multibanco (doc copy-paste error)

### Przelewy24 (Poland)

- Poland, **PLN and EUR** (unlike BLIK which is PLN only), 1 PLN minimum, 180-day refunds — bank redirect
- Same restrictions as Bancontact/EPS/iDEAL/MyBank: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
- JS SDK: `enable-funding=p24` (short alias); name+email fields (as in the earlier BLIK payment fields guide); no mark image
- Orders API: `payment_source.p24` with name + **email required** (unlike Bancontact/EPS name-only)

### MyBank (Italy)

- Italy/EUR only, no minimum, 180-day refunds — bank redirect
- Same restrictions as Bancontact/EPS/iDEAL: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
- JS SDK: name-only fields; no dedicated mark image; no self-serve onboarding links in docs
- Orders API: same auto-capture as Bancontact/EPS; `country_code: IT`; doc error: webhook heading mislabeled

### Multibanco (Portugal)

- Portugal/EUR only; **voucher** payment type (not bank redirect) — fundamentally different from other APMs
- **No minimum**, **maximum 99,999.99 EUR**, **no refunds**
- Non-instant settlement: buyer pays via online banking or ATM after receiving reference number
- No eligibility restrictions documented (no chargeback/capture-only limitations like other APMs)
- Merchant ships goods after receiving `PAYMENT.CAPTURE.COMPLETED` webhook
- JS SDK: `CHECKOUT.ORDER.APPROVED` returns `BARCODE_URL`; capture automatic; `PAYMENT.CAPTURE.DENIED` = voucher expired
- Orders API: 2-step (create order without payment_source → `confirm-payment-source`); `payment_reference` + `payment_entity` in GET response; 7-day payment window

### iDEAL (Netherlands)

- Netherlands/EUR only, **0.01 EUR minimum** (lowest of all APMs)
- Same restrictions as Bancontact/EPS: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
- Unique onboarding: Partners use Partner Referral API with `iDEAL` in `products` — **skip** `capabilities` array
- Merchants outside 32 listed countries need offline onboarding via Customer Success Manager + CIP process
- JS SDK: name-only fields; explicit onboarding error message documented (not seen in other APM guides)
- Orders API: two failure scenarios documented for non-onboarded merchants; `experience_context` inside `payment_source.ideal`

### EPS (Austria)

- Austria/EUR only, 1 EUR minimum
- Same restrictions as Bancontact: no chargebacks, capture-only, no billing agreements, global merchants (ex RU/JP/BR)
- JS SDK: payment fields collect **name only** (same as Bancontact; the earlier BLIK payment fields guide also collects email); `enable-funding=eps&currency=EUR`
- Orders API: same auto-capture pattern as Bancontact; `payment_source.eps` with `name` + `country_code: AT` (no email field)

### BLIK (Poland)

The [[source-paypal-portal-blik|December 26, 2026 BLIK guide]] specifies Polish payers, PLN, 33 listed seller countries and onboarding before acceptance. PayPal captures on approval. The dedicated December BLIK guide allows full, partial and multiple refunds within 13 months of capture. The July 15 BLIK guide and the [[source-paypal-portal-payment-methods|December 26 payment method comparison]] both list 180 days. The December guides disagree on the refund window. The [[source-paypal-portal-blik-js-sdk|JavaScript SDK v6 guide]] shows a hosted full-name field. The [[source-paypal-portal-blik-orders-api|Orders v2 guide]] uses the account holder’s name and directs merchants to wait for the completed capture webhook before fulfillment.

> [!warning] Check the guide and SDK version
> The [[source-paypal-apm-blik|earlier BLIK material]] described global merchant coverage with exclusions and collected email alongside the name in the JavaScript payment fields. Keep its amount, chargeback, billing and field restrictions tied to that integration. An omission in the December guide does not establish a product change.

Earlier guide details

- Poland/PLN only, 1 PLN minimum
- Same restrictions as Bancontact: no chargebacks, capture-only, no billing agreements, global merchants (ex RU/JP/BR)
- JS SDK: payment fields collect **name + email** (Bancontact collects name only); `enable-funding=blik&currency=PLN`
- Orders API: same auto-capture pattern as Bancontact; `payment_source.blik` includes optional `email` field (Bancontact does not)

### Bancontact (Belgium)

- Merchant eligibility: global (excluding Russia, Japan, Brazil)
- **No chargebacks**, no billing agreements, no shipping callbacks, no multiple seller payments
- **Capture only** (no authorization), online only
- JS SDK integration: `enable-funding=bancontact&currency=EUR`; payment fields collect name only; single-page or multi-page flow
- Orders API integration: `payment_source.bancontact` with `name` + `country_code`; `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for auto-capture; uses `application_context` (not `experience_context`)
- **Progressive Onboarding not supported** for APMs — onboard merchants before first payment
- German merchants use multi-page flow for local regulatory compliance

## Sunset APMs

- **giropay**: sunset June 30, 2024
- **Sofort**: sunset April 18, 2024

## Privacy Disclosure

Inform buyers that PayPal processes the payment. The [[source-paypal-portal-payment-methods|payment methods guide]] and the [[source-paypal-portal-platforms-checkout-apm|platforms guide]] give two options. Display the prescribed checkout text with a link to the PayPal privacy notice, or include the prescribed disclosure in your own privacy notice and show it before payment.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Standard APM Webhooks (shared reference)

The [[source-paypal-apm-subscribe-webhooks|earlier webhook subscription guide]] lists `CHECKOUT.ORDER.APPROVED`, `CHECKOUT.PAYMENT-APPROVAL.REVERSED`, `PAYMENT.CAPTURE.PENDING`, `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DENIED`. Register subscriptions through `POST /v1/notifications/webhooks`.

> [!warning] Failure events depend on the integration
> The December [[source-paypal-portal-blik-orders-api|BLIK Orders v2 guide]] uses `PAYMENT.CAPTURE.DECLINED`. The [[source-paypal-portal-pay-upon-invoice-integrate|Pay Upon Invoice integration guide]] uses `PAYMENT.CAPTURE.DENIED`. Check the method guide for the exact event names and fulfillment conditions.

## Sources

### Limited-release payment methods · January 1, 2027

- [[source-paypal-portal-klarna-overview]] — Klarna through PayPal covers deferred payment choices, merchant eligibility, capture and the refund window.
- [[source-paypal-portal-klarna-track-payment-status]] — Klarna payment reconciliation uses verified capture webhooks and a fallback order lookup.
- [[source-paypal-portal-afterpay]] — Afterpay covers UK and US installment payments, automatic capture and a 120-day refund window.
- [[source-paypal-portal-afterpay-orders-api]] — Afterpay Orders v2 requires an invoice ID, automatic capture settings and verified, deduplicated webhooks.
- [[source-paypal-portal-zip-overview]] — Zip through PayPal covers US and Australian buyers, capture on approval and T+3 settlement.
- [[source-paypal-portal-zip-track-payment-status]] — Zip reconciliation distinguishes order completion, capture success and capture denial.
- [[source-paypal-portal-zip-manage-refunds]] — Zip supports full and multiple partial refunds without a stated time limit and confirms each by webhook.

### December 2026 developer portal guides

- [[source-paypal-portal-platforms-checkout-apm-reference-lifecycle]] - 2026-12-26 · Platforms APM payment lifecycle for JavaScript SDK and Orders API-only checkout, with automatic or manual capture, three-hour reversal of uncaptured approved orders and fulfillment only after Capture `COMPLETED`

### December 2026 payment method guides

- [[source-paypal-portal-blik]] - 2026-12-26 · BLIK overview for Orders v2 and JavaScript SDK checkout in PLN for payers in Poland, with advance onboarding in 33 seller countries, automatic capture on approval, fulfillment after webhook confirmation of capture and refunds within 13 months of capture
- [[source-paypal-portal-blik-js-sdk]] - 2026-12-26 · BLIK JavaScript SDK v6 guide for pre-onboarded sellers accepting one-time PLN payments from payers in Poland, with automatic capture on approval and fulfillment after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-blik-orders-api]] - 2026-12-26 · BLIK Orders v2 server integration for PLN payments by payers in Poland, with upfront seller onboarding, automatic PayPal capture on approval and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-alfamart]] - 2026-12-26 · Alfamart cash voucher overview for Indonesian buyers and sellers in Australia, Canada, Mexico or the United States, covering Orders v2 and JavaScript SDK options, IDR payments without refunds and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-alfamart-js-sdk]] - 2026-12-26 · Alfamart JavaScript SDK v6 guide for PayPal’s button with seller approval and eligibility checks by seller account, buyer country and currency. Partners must have sellers complete onboarding before accepting payments. When `processing_instruction` is set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` in Orders v2, PayPal completes the order on buyer approval. Skip manual capture in this flow and fulfill only after confirmed capture success
- [[source-paypal-portal-alfamart-orders-v2-api]] - 2026-12-26 · Alfamart Orders v2 guide for onboarded sellers offering IDR cash payments to buyers in Indonesia through merchant-built checkout, with automatic capture and fulfillment after verified capture success
- [[source-paypal-portal-bizum]] - 2026-12-26 · Bizum overview for Orders v2 and the JavaScript SDK covering EUR payments by payers in Spain to pre-onboarded sellers in 29 countries, automatic capture on payer approval and authoritative webhook confirmation
- [[source-paypal-portal-bizum-js-sdk]] - 2026-12-26 · Bizum JavaScript SDK v6 guide for onboarded sellers accepting EUR payments from eligible payers in Spain, with pre-render eligibility checks, automatic PayPal capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED` webhooks
- [[source-paypal-portal-bizum-orders-api]] - 2026-12-26 · Bizum Orders v2 server guide for EUR payments by payers in Spain, requiring prior account manager contact and seller onboarding, with automatic PayPal capture on approval and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku]] - 2026-12-26 · DOKU Orders v2 and JavaScript SDK overview for listed seller countries and Indonesian buyers, covering IDR push payments, no refunds, automatic PayPal capture and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku-js-sdk]] - 2026-12-26 · DOKU JavaScript SDK v6 and Orders v2 one-time checkout guide for approved sellers, with seller, buyer country and currency checks before rendering, automatic PayPal capture on approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku-orders-v2-api]] - 2026-12-26 · DOKU Orders v2 API guide for custom checkout with Indonesian buyers and IDR presentment and processing, seller onboarding before payment for partners, automatic PayPal capture on approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-dragonpay]] - 2026-12-26 · Dragonpay overview for Orders v2 and the JavaScript SDK (version unspecified) covering Philippine buyers, eligible sellers outside the Philippines, PHP payments without refunds and fulfillment on `PAYMENT.CAPTURE.COMPLETED` even if the buyer never returns
- [[source-paypal-portal-dragonpay-js-sdk]] - 2026-12-26 · Dragonpay JavaScript SDK v6 and Orders v2 guide for eligible sellers and Philippine buyers paying in PHP, with automatic order completion on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-dragonpay-orders-v2-api]] - 2026-12-26 · Dragonpay Orders v2 custom checkout guide for buyers in the Philippines with PHP presentment and processing, enablement approval, partners onboarding their sellers before those sellers accept payments, automatic capture on approval and fulfillment after verified capture success
- [[source-paypal-portal-estonia-banks]] - 2026-12-26 · Estonia Banks overview for Orders v2 and JavaScript SDK integrations, covering eligible seller countries, EUR push transfers from buyers in Estonia, automatic capture and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`, with no refunds, disputes or vaulting
- [[source-paypal-portal-estonia-banks-js-sdk]] - 2026-12-26 · Estonia Banks one-time payments with JavaScript SDK v6 and Orders v2 for pre-onboarded sellers, with eligibility checks before rendering, automatic completion on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-estonia-banks-orders-v2-api]] - 2026-12-26 · Estonia Banks Orders v2 server integration for sellers onboarded in advance and buyers in Estonia, with EUR presentment and processing, automatic capture on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-fiuu-cash]] - 2026-12-26 · Fiuu Cash overview for Orders v2 and JavaScript SDK checkout with Malaysian buyers and Australian, Canadian, Mexican or US sellers, MYR cash payments, automatic capture on approval, webhook-confirmed fulfillment and no refunds
- [[source-paypal-portal-fiuu-cash-js-sdk]] - 2026-12-26 · Fiuu Cash JavaScript SDK v6 and Orders v2 guide for eligible sellers accepting MYR payments from buyers in Malaysia, with automatic order completion on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-fiuu-cash-orders-v2-api]] - 2026-12-26 · Fiuu Cash Orders v2 custom checkout for sellers approved to accept Fiuu Cash from buyers in Malaysia, with MYR presentment and processing, automatic PayPal capture and fulfillment on verified capture success even if the buyer closes checkout
- [[source-paypal-portal-floa]] - 2026-12-26 · Floa pay later overview for Orders v2 API and JavaScript SDK, covering EUR capture-only ecommerce in seven payer and 33 seller countries, automatic capture on payer approval, fulfillment after webhook confirmation of payment and no refunds or vaulting
- [[source-paypal-portal-floa-js-sdk]] - 2026-12-26 · Floa JavaScript SDK v6 guide for eligible seller accounts and payers located in one of seven supported European countries, with EUR orders, automatic PayPal capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-floa-orders-api]] - 2026-12-26 · Floa server-side Orders v2 guide for approved sellers accepting EUR from payers in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain, with automatic PayPal capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-gopay]] - 2026-12-26 · GoPay wallet overview for eligible sellers accepting IDR from Indonesian payers through Orders v2 or the JavaScript SDK, with automatic PayPal capture, asynchronous webhook confirmation and no vaulting or subscriptions
- [[source-paypal-portal-gopay-js-sdk]] - 2026-12-26 · GoPay JavaScript SDK v6 guide for onboarded sellers accepting one-time IDR payments from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-gopay-orders-v2-api]] - 2026-12-26 · GoPay Orders v2 API guide for pre-onboarded sellers accepting IDR from payers in Indonesia, with automatic capture after approval, verified completion webhooks and fallback capture checks for missed or delayed events
- [[source-paypal-portal-indomaret]] - 2026-12-26 · Indomaret cash payments overview for Orders v2 API and JavaScript SDK, covering Indonesian payers, AU/CA/MX/US sellers, IDR payments with USD settlement, webhook confirmation of PayPal capture and no refunds through PayPal
- [[source-paypal-portal-indomaret-js-sdk]] - 2026-12-26 · Indomaret JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting IDR from payers in Indonesia, with automatic capture on in-store payment and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-indomaret-orders-v2-api]] - 2026-12-26 · Indomaret Orders v2 server checkout without the JavaScript SDK for approved sellers accepting IDR cash payments from payers in Indonesia, with automatic capture, verified completion before fulfillment and no refunds
- [[source-paypal-portal-indonesia-banks]] - 2026-12-26 · Indonesia Banks overview for Orders v2 and the JavaScript SDK covering IDR push payments by Indonesian payers to sellers in listed countries, automatic capture, authoritative asynchronous webhooks and no PayPal refunds or disputes
- [[source-paypal-portal-indonesia-banks-js-sdk]] - 2026-12-26 · Indonesia Banks JavaScript SDK v6 and Orders v2 guide for approved sellers accepting IDR from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-indonesia-banks-orders-v2-api]] - 2026-12-26 · Indonesia Banks Orders v2 server integration without the JavaScript SDK for IDR payments by payers in Indonesia, with prior seller onboarding, automatic capture and capture verification before fulfillment
- [[source-paypal-portal-jenius-pay]] - 2026-12-26 · Jenius Pay overview for Indonesian buyers and listed seller countries outside Indonesia, covering IDR push payments, Orders v2 redirects, automatic capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no refunds
- [[source-paypal-portal-jenius-pay-js-sdk]] - 2026-12-26 · Jenius Pay JavaScript SDK v6 and Orders v2 guide for onboarded sellers, with buyer country and currency eligibility checks, automatic order completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-jenius-pay-orders-v2-api]] - 2026-12-26 · Jenius Pay Orders v2 custom checkout for pre-onboarded sellers and buyers in Indonesia paying in IDR, with automatic capture on approval and fulfillment based on confirmed capture, not order status alone
- [[source-paypal-portal-kredivo]] - 2026-12-26 · Kredivo buy now, pay later overview for Orders v2 API and JavaScript SDK integrations, covering eligible seller countries, capture-only IDR payments for Indonesian payers, automatic PayPal capture on approval, webhook confirmation and no refunds through PayPal
- [[source-paypal-portal-kredivo-js-sdk]] - 2026-12-26 · Kredivo JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting IDR from payers in Indonesia, with automatic PayPal capture and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-kredivo-orders-v2-api]] - 2026-12-26 · Kredivo Orders v2 server integration for onboarded sellers accepting IDR from payers in Indonesia, with automatic capture after approval, verified capture completion before fulfillment and no refunds
- [[source-paypal-portal-latvia-banks]] - 2026-12-26 · Latvia Banks overview and Orders v2 and JavaScript SDK integration options for eligible sellers accepting EUR bank transfers from buyers in Latvia, with no refunds, disputes or vaulting and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-latvia-banks-js-sdk]] - 2026-12-26 · Latvia Banks JavaScript SDK v6 and Orders v2 guide for one-time pop-up payments, with seller, buyer country and currency eligibility checks, automatic order completion on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-latvia-banks-orders-v2-api]] - 2026-12-26 · Latvia Banks Orders v2 guide for merchant-built checkouts serving buyers in Latvia in EUR, covering seller enablement, automatic capture and how to verify capture status and amount when webhooks are late or missing
- [[source-paypal-portal-linkaja]] - 2026-12-26 · LinkAja payment overview for Indonesian buyers and sellers in listed countries, covering IDR wallet redirects, Orders v2 and JavaScript SDK options, automatic capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no seller-initiated refunds
- [[source-paypal-portal-linkaja-js-sdk]] - 2026-12-26 · LinkAja JavaScript SDK v6 one-time checkout guide covering enablement approval, seller and buyer eligibility checks, automatic Orders v2 completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED` events
- [[source-paypal-portal-linkaja-orders-v2-api]] - 2026-12-26 · LinkAja Orders v2 custom checkout guide for approved sellers serving buyers in Indonesia in IDR, with automatic PayPal capture on approval and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-lithuania-banks]] - 2026-12-26 · Lithuania Banks overview for eligible ecommerce sellers accepting EUR push transfers from buyers in Lithuania via Orders v2 or the JavaScript SDK (version unspecified), with automatic PayPal capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no refunds, disputes or vaulting
- [[source-paypal-portal-lithuania-banks-js-sdk]] - 2026-12-26 · Lithuania Banks JavaScript SDK v6 guide for approved, onboarded sellers covering buyer country and currency eligibility, Orders v2 automatic completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-lithuania-banks-orders-v2-api]] - 2026-12-26 · Lithuania Banks Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Lithuania, with EUR presentment and processing, automatic capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-ovo]] - 2026-12-26 · OVO wallet overview for Orders v2 and the JavaScript SDK covering Indonesian payers, eligible seller countries, capture-only IDR payments, USD settlement at T+3, automatic capture with webhook confirmation and no PayPal refunds or vaulting
- [[source-paypal-portal-ovo-js-sdk]] - 2026-12-26 · OVO JavaScript SDK v6 guide for approved sellers accepting IDR from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-ovo-orders-v2-api]] - 2026-12-26 · OVO Orders v2 guide for merchant-controlled checkout without the JavaScript SDK, seller enablement, IDR payments by payers in Indonesia, automatic capture on approval, verified capture confirmation before fulfillment and no refunds
- [[source-paypal-portal-oxxopay]] - 2026-12-26 · OxxoPay overview for Orders v2 API and JavaScript SDK cash vouchers for Mexican payers and pre-onboarded AU, CA, MX or US sellers, MXN 1.00–10,000.00, capture only, with a five-day default and webhook confirmation after in-store payment
- [[source-paypal-portal-oxxopay-js-sdk]] - 2026-12-26 · OxxoPay JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting payments from payers in Mexico, MXN 1.00–10,000.00, with fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-oxxopay-orders-api]] - 2026-12-26 · OxxoPay Orders v2 server guide for onboarded sellers accepting MXN 1.00–10,000.00 cash vouchers from payers in Mexico, with up to five days to pay and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-pay-upon-invoice]] - 2026-12-26 · Pay Upon Invoice with Ratepay overview for approved German B2C merchants and German buyers, with 30-day SME terms and 14-day terms requiring PayPal coordination for large enterprises from 20 November 2026
- [[source-paypal-portal-pay-upon-invoice-integrate]] - 2026-12-26 · Pay Upon Invoice with Ratepay integration guide for JavaScript SDK v5 and Orders v2 covering merchant approval, physical goods only, required FraudNet and legal notices, and capture confirmation after `PENDING_APPROVAL`
- [[source-paypal-portal-pay-upon-invoice-fraudnet]] - 2026-12-26 · Pay Upon Invoice FraudNet integration guide for merchants using JavaScript and `noscript` at checkout and passing the same session ID in the Orders v2 Create order `PAYPAL-CLIENT-METADATA-ID` header
- [[source-paypal-portal-paysafecard]] - 2026-12-26 · PaysafeCard prepaid PIN overview for Orders v2 and JavaScript SDK integrations in Australia, Canada, Mexico and the United States as seller markets, with 37 payer countries and capture-only payments requiring webhook confirmation before fulfillment
- [[source-paypal-portal-paysafecard-js-sdk]] - 2026-12-26 · PaysafeCard JavaScript SDK v6 one-time pop-up guide covering seller account and payer country eligibility before rendering, Orders v2 auto-capture on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-paysafecard-orders-api]] - 2026-12-26 · PaysafeCard Orders v2 server integration for approved sellers, eligible payer countries and supported currencies, with partners required to onboard sellers before they accept payments, automatic capture on payer approval and verified capture success required before fulfillment
- [[source-paypal-portal-paysera]] - 2026-12-26 · Paysera wallet overview for Orders v2 and JavaScript SDK covering EUR capture-only payments for Estonian, Latvian and Lithuanian payers and sellers in 33 listed countries, webhook-confirmed fulfillment and no vaulting, refunds or disputes
- [[source-paypal-portal-paysera-js-sdk]] - 2026-12-26 · Paysera JavaScript SDK v6 guide for onboarded sellers accepting EUR from payers in EE, LV or LT, with Orders v2 auto-capture, capture checks in `onApprove` and idempotent fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-paysera-orders-api]] - 2026-12-26 · Paysera Orders v2 server-side guide for pre-onboarded sellers accepting EUR from payers in EE, LV or LT, with automatic capture on approval, verified `PAYMENT.CAPTURE.COMPLETED` before fulfillment and no refunds
- [[source-paypal-portal-payu]] - 2026-12-26 · PayU bank redirect overview for Orders v2 and JavaScript SDK checkout in CZK and PLN for Czech and Polish payers, with 33 eligible seller countries, upfront onboarding, capture only and webhook-confirmed fulfillment
- [[source-paypal-portal-payu-js-sdk]] - 2026-12-26 · PayU JavaScript SDK v6 one-time checkout guide for sellers onboarded before payment and payers in Poland or Czechia using PLN or CZK, with Orders v2 automatic capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-payu-orders-api]] - 2026-12-26 · PayU Orders v2 server integration for pre-onboarded sellers and payers in Poland or Czechia using PLN or CZK, with automatic PayPal capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-pix-international]] - 2026-12-26 · Pix International overview for Orders v2 and the JavaScript SDK covering listed seller countries, BRL push payments from buyers in Brazil, automatic PayPal capture, fulfillment only after `PAYMENT.CAPTURE.COMPLETED` and no refunds or vaulting
- [[source-paypal-portal-pix-international-js-sdk]] - 2026-12-26 · Pix International JavaScript SDK v6 and Orders v2 one-time payment guide covering prior seller onboarding, buyer country and currency eligibility, automatic PayPal capture and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-pix-international-orders-v2-api]] - 2026-12-26 · Pix International Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Brazil, with BRL presentment and processing, automatic capture on approval and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay]] - 2026-12-26 · Scalapay overview for Orders v2 and JavaScript SDK checkout in EUR, with nine European buyer markets, separate seller eligibility and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay-js-sdk]] - 2026-12-26 · Scalapay JavaScript SDK v6 one-time popup payments with Orders v2 for onboarded sellers and eligible buyer countries and currencies, automatic completion on approval, no manual capture and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay-orders-v2-api]] - 2026-12-26 · Scalapay Orders v2 custom checkout guide for pre-onboarded sellers and buyers in nine European countries, with EUR-only payments, automatic capture on approval, no separate capture call and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-skrill]] - 2026-12-26 · Skrill payment overview for worldwide buyers and sellers in listed countries, covering Orders v2 redirects, automatic capture after buyer approval, fulfillment on `PAYMENT.CAPTURE.COMPLETED` and the JavaScript SDK option
- [[source-paypal-portal-skrill-js-sdk]] - 2026-12-26 · Skrill JavaScript SDK v6 and Orders v2 guide for approved, onboarded sellers covering buyer country and currency eligibility, automatic order completion, reading the order in `onApprove` and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-skrill-orders-v2-api]] - 2026-12-26 · Skrill Orders v2 guide for custom checkout in EUR, GBP and USD with prior seller onboarding, automatic capture on buyer approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-thailand-banks]] - 2026-12-26 · Thailand Banks overview for Orders v2 and JavaScript SDK checkout in THB for buyers in Thailand and sellers in listed countries, with automatic capture on approval, fulfillment after webhook confirmation of capture and no refunds or vaulting
- [[source-paypal-portal-thailand-banks-js-sdk]] - 2026-12-26 · Thailand Banks JavaScript SDK v6 and Orders v2 guide for one-time THB checkout with prior seller onboarding and eligibility checks, automatic completion on approval, no manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-thailand-banks-orders-v2-api]] - 2026-12-26 · Thailand Banks Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Thailand, with THB presentment and processing, automatic capture on approval, no separate capture call and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-verkkopankki]] - 2026-12-26 · Verkkopankki overview for Orders v2 and the JavaScript SDK covering EUR bank redirects for Finnish payers and sellers in 33 eligible countries, automatic capture on bank approval, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and refunds within 14 days of capture
- [[source-paypal-portal-verkkopankki-js-sdk]] - 2026-12-26 · Verkkopankki JavaScript SDK v6 one-time checkout guide for onboarded sellers accepting EUR from payers in Finland, with automatic PayPal capture on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-verkkopankki-orders-api]] - 2026-12-26 · Verkkopankki server-side Orders v2 guide for pre-onboarded sellers accepting EUR from payers in Finland, with automatic PayPal capture on approval and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-wero]] - 2026-12-26 · Wero Orders v2 and JavaScript SDK overview for EU ecommerce sellers accepting EUR payments from buyers in Belgium, France, Germany, Luxembourg and the Netherlands, with automatic capture and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-wero-js-sdk]] - 2026-12-26 · Wero one-time checkout with JavaScript SDK v6 and Orders v2 for approved, onboarded sellers · Check eligibility before rendering, skip manual capture on automatic completion and fulfill on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-wero-orders-v2-api]] - 2026-12-26 · Wero Orders v2 custom checkout guide for onboarded sellers accepting EUR from buyers in Belgium, France, Germany, Luxembourg or the Netherlands, with automatic capture on approval, no separate capture call and fulfillment on `PAYMENT.CAPTURE.COMPLETED`

### Other sources

- [[source-paypal-portal-boleto-bancario]] - 2026-12-26 · Beta JavaScript SDK v5 and Orders v2 guide for Brazil-only merchants accepting capture-only Boleto vouchers in BRL up to 35,000, with voucher retrieval on approval and delivery after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-grabpay]] - 2026-12-26 · Beta Orders v2 guide to GrabPay wallet redirects for Singapore buyers, the SGD 5,000 limit, refunds within 365 days and automatic PayPal capture after buyer approval with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`
- [[source-paypal-portal-mbway]] - 2026-12-26 · Beta Orders v2 guide for Portugal’s MB WAY wallet, online EUR purchases with automatic capture after in-app approval, merchant enablement excluding Russia, Japan and Brazil, and upfront merchant onboarding for partners
- [[source-paypal-portal-payment-methods]] - 2026-12-26 · PayPal payment method comparison covering buyer flows, funds availability, seller eligibility and refund limits, with OxxoPay seller countries linked separately and support ended for giropay and Sofort
- [[source-paypal-portal-payment-methods-error-codes]] - 2026-12-26 · Alternative payment method cancel URL error codes and when to retry `order_completion_in_progress` after customer approval while PayPal is still capturing an `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` order
- [[source-paypal-portal-przelewy24]] - 2026-12-26 · Przelewy24 bank redirects for buyers in Poland via JavaScript SDK payment fields or the Orders REST API, with capture-only orders. Merchants in Russia, Japan and Brazil are excluded. Eligible merchants need a company tax ID or VAT number, and individuals without a separately registered company are ineligible
- [[source-paypal-portal-satispay]] - 2026-12-26 · Beta Orders v2 guide to Satispay EUR wallet redirects and capture verification for 18 listed seller countries, with enablement approval, upfront partner onboarding of merchants and refunds within 90 days

- [[source-paypal-portal-platforms-checkout-apm]] - 2026-12-26 · JavaScript SDK v5 Platforms checkout guide for select partners covering APM display defaults, incompatible configurations and webhook recovery of buyer-approved but unfinished payments
- [[source-paypal-portal-platforms-checkout-apm-pay-upon-invoice]] - 2026-12-26 · Platforms guide to Pay Upon Invoice with Ratepay in Germany, upfront merchant onboarding, 30-day SME terms and the 14-day term large enterprises must arrange with PayPal before 20 November 2026 to continue offering it from that date

- [[source-paypal-payment-methods-reference]] — Full payment method catalog: 18 entries; Google Pay mis-labeled "bank redirect"; Apple Pay "US only" (contradicts 34-country guide); iDEAL BIC restriction footnote; Multibanco absent
- [[source-paypal-apm-error-codes]] — Error code reference: 19 codes in `cancel_url` query params; `payee_not_enabled`, `currency/country_not_supported`, `order_complete_on_payment_approval`
- [[source-paypal-apm-style-reference]] — Payment fields style reference: 11 variables + 6 CSS rules; `paypal.FUNDING.OXXO` in example (the July 2025 [[source-paypal-apm-overview|APM overview table]] omitted OXXO)
- [[source-paypal-apm-js-sdk-reference]] — JS SDK reference: `paypal.FUNDING.*` constants (7 active + 2 sunset); vertical-layout-only; comma-separated `enable-funding`; `isEligible()` pattern; Trustly/Multibanco absent
- [[source-paypal-apm-handle-uncaptured-payments]] — Uncaptured payment reference: `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook; **3-hour default capture window** (merchant-configurable); cancel + refund
- [[source-paypal-apm-method-icons]] — APM icon reference: color+white SVGs for Bancontact/BLIK/eps/iDEAL/MyBank/Przelewy24; iDEAL has no white variant; hosted at paypalobjects.com
- [[source-paypal-apm-subscribe-webhooks]] — Webhook subscription reference: 5 core events, registration via Webhooks API, webhook ID response
- [[source-paypal-apm-overview]] — APM overview: full table, payment type taxonomy, refund windows, sunset notices
- [[source-paypal-apm-apple-pay]] — Apple Pay integration: domain validation, 4 SDK touchpoints, non-Safari support, 34 countries/22 currencies, go-live onboarding
- [[source-paypal-apm-trustly]] — Trustly (12 EU countries/5 currencies): broadest bank redirect coverage; 365-day refunds; non-instant (7-day) settlement; different merchant exclusions
- [[source-paypal-apm-przelewy24]] — Przelewy24 bank redirects in Poland support PLN and EUR. EUR support distinguishes this method from BLIK.
- [[source-paypal-apm-mybank]] — MyBank (Italy/EUR): no minimum, same restrictions as Bancontact/EPS/iDEAL (capture-only, no chargebacks)
- [[source-paypal-apm-multibanco]] — Multibanco (Portugal/EUR): voucher (non-instant), no minimum, 99,999.99 max, no refunds, no eligibility restrictions
- [[source-paypal-apm-ideal]] — iDEAL (Netherlands/EUR): 0.01 EUR min, unique onboarding (ISU skip capabilities, offline via CSM for unlisted countries)
- [[source-paypal-apm-swish]] — Swish (Sweden/SEK): push payment, 13-month refunds, 2 integration patterns (PayPal-hosted vs Merchant-hosted with `qr_details.qr_image`)
- [[source-paypal-apm-crypto]] — Pay with Crypto (US merchants, global buyers): ~100 cryptos, auto local-currency settlement, refunds in PYUSD, no PayPal account needed
- [[source-paypal-apm-pay-upon-invoice]] — Pay upon Invoice/Ratepay (Germany): BNPL, 5–2500 EUR, immediate merchant funding, VAT ID requested, date of birth collected, 10-business-day merchant deadline to respond to disputes with evidence
- [[source-paypal-apm-google-pay]] — Google Pay: 36 countries, all browsers, dual SDK, `confirmOrder`/`initiatePayerAction`, Japan PAN_ONLY override
- [[source-github-v6-web-sdk-sample-integration]] — v6 session constructors, eligibility checks, sandbox examples, and completion discrepancy
- [[source-github-paypal-js]] — package-qualified core v11 LPM component and session type contracts
- [[source-paypal-apm-eps]] — EPS (Austria/EUR): same restrictions as Bancontact and the earlier BLIK guide (capture-only, no chargebacks, global ex RU/JP/BR)
- [[source-paypal-apm-blik]] — Earlier BLIK guide for Poland and PLN with the same restrictions as Bancontact (capture-only, no chargebacks, global ex RU/JP/BR)
- [[source-paypal-apm-bancontact]] — Bancontact (Belgium): capture-only, no chargebacks, JS SDK integration (single/multi-page), Progressive Onboarding not supported for APMs

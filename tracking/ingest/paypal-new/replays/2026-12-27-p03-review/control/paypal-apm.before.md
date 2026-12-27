---
title: "PayPal Alternative Payment Methods (APMs)"
type: concept
category: technology
tags: [paypal, apm, bank-redirect, local-payment-methods, apple-pay, google-pay, ideal, bancontact, trustly, pay-upon-invoice]
---

## PayPal Alternative Payment Methods (APMs)

Non-card, non-PayPal-wallet payment options that PayPal supports for checkout. Covers bank redirects, digital wallets, vouchers, and deferred payments — enabling local payment preferences across Europe and beyond.

## APM Summary Table

| APM | Type | Flow | Countries | Notable |
| --- | --- | --- | --- | --- |
| Apple Pay | push | direct | Multi-country | 180-day refund |
| Google Pay | push | direct | Multi-country | 180-day refund |
| Bancontact | bank redirect | redirect | Belgium | Popular in BE |
| BLIK | bank redirect | redirect | Poland | PLN only |
| eps | bank redirect | redirect | Austria | EUR only |
| iDEAL | bank redirect | redirect | Netherlands | 0.01 EUR min; used by >50% of NL online shoppers |
| MyBank | bank redirect | redirect | Italy | EUR only |
| Przelewy24 | bank redirect | redirect | Poland | PLN + EUR |
| Trustly | bank redirect | redirect | 12 European countries | **365-day refund window** |
| Multibanco | voucher | redirect | Portugal | No minimum; **no refunds** |
| Pay upon Invoice | deferred | direct | Germany | 5 EUR min; pay after delivery |

## Payment Flow Types

- **Direct**: no redirect; payment completed inline (Apple Pay, Google Pay, Pay upon Invoice)
- **Redirect**: payer sent to external bank/provider to authorize, then returned to merchant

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
- **Refunds up to 13 months** (longest of all APMs)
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
- B2C only. A VAT ID and acceptance of separate Ratepay terms are required. For simplified integrations, the platforms guide requires shipment within seven calendar days.
- **Digital/virtual goods prohibited**
- Buyer info: full name, email, delivery + billing address, **date of birth**, phone (most extensive of all APMs)
- Dispute: 10-business-day response; retain proof 180 days; `notify_buyer: false` in Add Tracking API
- Error handling: must display Ratepay-specific error if risk declined (not generic error)
- Integrate the FraudNet JS library and PUI Legal Component for `PHYSICAL_GOODS`. The response status is `PENDING_APPROVAL`. Use `payment_reference` and `deposit_bank_details` on the buyer invoice.
- The [[source-paypal-portal-platforms-checkout-apm|platforms guide]] covers `CHECKOUT.ORDER.APPROVED` for recovering unfinished payments. The [[source-paypal-portal-v5-checkout-uncaptured-payments|Checkout v5 guide]] describes `CHECKOUT.PAYMENT-APPROVAL.REVERSED` for missed captures across payment methods, including iDEAL.
- FraudNet: `f` param (session ID) sent as `PAYPAL-CLIENT-METADATA-ID` header; `s` param = `<merchant_id>_<page_id>`; fixed `fncls` key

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
- Same restrictions as Bancontact/BLIK/EPS/iDEAL/MyBank: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
- JS SDK: `enable-funding=p24` (short alias); name+email fields (same as BLIK); no mark image
- Orders API: `payment_source.p24` with name + **email required** (unlike Bancontact/EPS name-only)

### MyBank (Italy)

- Italy/EUR only, no minimum, 180-day refunds — bank redirect
- Same restrictions as Bancontact/BLIK/EPS/iDEAL: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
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
- Same restrictions as Bancontact/BLIK/EPS: no chargebacks, capture-only, global merchants (ex RU/JP/BR)
- Unique onboarding: Partners use Partner Referral API with `iDEAL` in `products` — **skip** `capabilities` array
- Merchants outside 32 listed countries need offline onboarding via Customer Success Manager + CIP process
- JS SDK: name-only fields; explicit onboarding error message documented (not seen in other APM guides)
- Orders API: two failure scenarios documented for non-onboarded merchants; `experience_context` inside `payment_source.ideal` (vs `application_context` at root for other APMs)

### EPS (Austria)

- Austria/EUR only, 1 EUR minimum
- Same restrictions as Bancontact/BLIK: no chargebacks, capture-only, no billing agreements, global merchants (ex RU/JP/BR)
- JS SDK: payment fields collect **name only** (same as Bancontact; BLIK also collects email); `enable-funding=eps&currency=EUR`
- Orders API: same auto-capture pattern as Bancontact; `payment_source.eps` with `name` + `country_code: AT` (no email field)

### BLIK (Poland)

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

Merchants using PayPal APMs must disclose to payers that PayPal processes the payment — either via checkout text or a pre-payment privacy notice linking to the PayPal Privacy Statement.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Standard APM Webhooks (shared reference)

All APMs use these 5 core webhooks: `CHECKOUT.ORDER.APPROVED`, `CHECKOUT.PAYMENT-APPROVAL.REVERSED`, `PAYMENT.CAPTURE.PENDING`, `PAYMENT.CAPTURE.COMPLETED`, `PAYMENT.CAPTURE.DENIED`. Registered via `POST /v1/notifications/webhooks`.

## Sources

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
- [[source-paypal-apm-style-reference]] — Payment fields style reference: 11 variables + 6 CSS rules; `paypal.FUNDING.OXXO` in example (OXXO = unlisted Mexican voucher APM)
- [[source-paypal-apm-js-sdk-reference]] — JS SDK reference: `paypal.FUNDING.*` constants (7 active + 2 sunset); vertical-layout-only; comma-separated `enable-funding`; `isEligible()` pattern; Trustly/Multibanco absent
- [[source-paypal-apm-handle-uncaptured-payments]] — Uncaptured payment reference: `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook; **3-hour default capture window** (merchant-configurable); cancel + refund
- [[source-paypal-apm-method-icons]] — APM icon reference: color+white SVGs for Bancontact/BLIK/eps/iDEAL/MyBank/Przelewy24; iDEAL has no white variant; hosted at paypalobjects.com
- [[source-paypal-apm-subscribe-webhooks]] — Webhook subscription reference: 5 core events, registration via Webhooks API, webhook ID response
- [[source-paypal-apm-overview]] — APM overview: full table, payment type taxonomy, refund windows, sunset notices
- [[source-paypal-apm-apple-pay]] — Apple Pay integration: domain validation, 4 SDK touchpoints, non-Safari support, 34 countries/22 currencies, go-live onboarding
- [[source-paypal-apm-trustly]] — Trustly (12 EU countries/5 currencies): broadest bank redirect coverage; 365-day refunds; non-instant (7-day) settlement; different merchant exclusions
- [[source-paypal-apm-przelewy24]] — Przelewy24 (Poland/PLN+EUR): same restrictions as other bank redirect APMs; EUR support distinguishes from BLIK
- [[source-paypal-apm-mybank]] — MyBank (Italy/EUR): no minimum, same restrictions as Bancontact/BLIK/EPS/iDEAL (capture-only, no chargebacks)
- [[source-paypal-apm-multibanco]] — Multibanco (Portugal/EUR): voucher (non-instant), no minimum, 99,999.99 max, no refunds, no eligibility restrictions
- [[source-paypal-apm-ideal]] — iDEAL (Netherlands/EUR): 0.01 EUR min, unique onboarding (ISU skip capabilities, offline via CSM for unlisted countries)
- [[source-paypal-apm-swish]] — Swish (Sweden/SEK): push payment, 13-month refunds, 2 integration patterns (PayPal-hosted vs Merchant-hosted with `qr_details.qr_image`)
- [[source-paypal-apm-crypto]] — Pay with Crypto (US merchants, global buyers): ~100 cryptos, auto local-currency settlement, refunds in PYUSD, no PayPal account needed
- [[source-paypal-apm-pay-upon-invoice]] — Pay upon Invoice/Ratepay (Germany): BNPL, 5–2500 EUR, immediate merchant funding, VAT ID required, date of birth collected, 10-day dispute window
- [[source-paypal-apm-google-pay]] — Google Pay: 36 countries, all browsers, dual SDK, `confirmOrder`/`initiatePayerAction`, Japan PAN_ONLY override
- [[source-github-v6-web-sdk-sample-integration]] — v6 session constructors, eligibility checks, sandbox examples, and completion discrepancy
- [[source-github-paypal-js]] — package-qualified core v11 LPM component and session type contracts
- [[source-paypal-apm-eps]] — EPS (Austria/EUR): same restrictions as Bancontact/BLIK (capture-only, no chargebacks, global ex RU/JP/BR)
- [[source-paypal-apm-blik]] — BLIK (Poland/PLN): same restrictions as Bancontact (capture-only, no chargebacks, global ex RU/JP/BR)
- [[source-paypal-apm-bancontact]] — Bancontact (Belgium): capture-only, no chargebacks, JS SDK integration (single/multi-page), Progressive Onboarding not supported for APMs

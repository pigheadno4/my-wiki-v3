---
title: "Pay by Bank (US) Web Component integration"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/pay-by-bank-us/web-component"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/pay-by-bank-us/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/pay-by-bank-us/web-component/2026-09-15.md"
tags: [adyen, pay-by-bank-us, web, components, ach, capture, online-payments, tokenization]
---

## Overview

The 2026-12-27 Pay by Bank (US) guide requires an existing Sessions or Advanced Web Components integration at v5.70.0 or later and directs merchants to contact Adyen Support to add the method in Customer Area. The mandatory payment terms message has a Component setting available from v6.46.0 (lines 23–39, 101–111).

## Key takeaways

Only US is supported. The shopper’s country determines which banks appear. The /sessions table marks countryCode required despite describing a US default on omission. For /payments it is optional, defaults to US and is recommended (lines 49–67).

For new and stored bank accounts, configure disclaimerMessage to link to payment terms above the payment button. Match placeholders in the message string to linkText and valid HTTPS link values in order. A non-string message or invalid matched URL hides the entire message (lines 101–156).

Components handles redirects and payment outcomes. Adyen strongly recommends immediate capture because authorization does not reserve funds. Asynchronous ACH capture still carries insufficient-funds risk (lines 158–172).

For recurring tokenized payments, Adyen strongly recommends explicit shopper permission. Disclosing the schedule and amount reduces chargeback risk (lines 174–184).

Tests cover payments and chargebacks with limited refusal scenarios. Live acceptance requires live Customer Area setup and completed Plaid registration. Adyen signals readiness through paymentMethod.created (lines 186–241).

> [!info] Documentation changes
> On 2026-09-15, the guide went directly from mounting the Component to redirect handling (lines 67–105). On 2026-12-27, it retains the checkout DOM and mounting instructions and adds a mandatory message above the payment button linking to the merchant’s payment terms for new and stored bank accounts. The form works without the message. The guide documents disclaimerMessage from v6.46.0 and gives no earlier-version implementation (lines 69–111, 123–138). September’s omission does not establish when the obligation took effect. The earlier summary’s reference to v5.x.x or earlier describes the construction example only. Both captures require v5.70.0 or later for Sessions and Advanced despite that example’s broader heading (2026-09-15 lines 25–37, 91–97, 2026-12-27 lines 27–39, 93–99). The /sessions countryCode required marker still conflicts with the stated US default on omission. The optional /payments field, immediate-capture recommendation, recurring permission advice and Plaid registration requirement remain unchanged (2026-09-15 lines 47–65, 107–125, 178–182, 2026-12-27 lines 49–67, 166–184, 237–241).

## Related

- [[adyen]] · [[adyen-online-payments]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Pay by Bank (US) Web Components add-on (metadata last modified 2019-09-06, captured 2026-09-15) covers existing Sessions and Advanced integrations, a `PayByBankUS` Component, country-code guidance, capture risk, recurring tokenization, TEST scenarios and a partner-registration gate for live use. **Authorization checks do not hold the shopper's bank funds**; capture can fail for insufficient funds even when initiated immediately. [[adyen]] [[adyen-online-payments]] [[adyen-payment-capture]]

### Key takeaways · 2026-09-15

- Both **Sessions** and **Advanced** requirements call for an existing Web Components integration at **v5.70.0 or later** and contacting Support to add Pay by Bank (US) in Customer Area. For v6 the named import is `PayByBankUS` and construction uses `new PayByBankUS(checkout)`; v5.x.x or earlier uses `checkout.create('paybybank_AIS_DD')`. The v6 import-guide link is labeled Components but contains `integration=Drop-in`; verify the Web Components base guide rather than using that link as an exact route. See raw lines 21–45 and 67–97.
- The `/sessions` table marks `countryCode` required while its description says only **US** is supported and US is the default when omitted. Preserve that table/description tension rather than asserting a universal requiredness rule. The `/payments` table marks `countryCode` optional, defaults to US, and **recommends** sending it for potential future non-US bank support; that future possibility is not current support. Both say country determines banks shown by the partner. See raw lines 47–65.
- The existing Components integration handles redirect and payment outcome; this page prescribes no additional method-specific redirect or outcome code. It does not give an authorization response example or make a return transition final-payment proof. See raw lines 99–105.
- Adyen **strongly recommends** capturing immediately: Plaid checks account balance and risk at authorization, but the issuing bank does not hold those funds. Balance can become insufficient before capture, and even immediate capture has this risk because ACH Direct Debit capture is asynchronous. This recommendation is not a guarantee of funds or settlement. See raw lines 107–113.
- The page says Pay by Bank (US) supports tokenization for recurring transactions and **strongly recommends** explicit shopper permission plus a clear schedule and amount to reduce chargeback risk. It delegates token creation, subsequent use and management to the general Tokenization guide rather than specifying a method-specific token request here. [[adyen-tokenization]] See raw lines 115–125.
- TEST can use amount scenarios (USD 3.53 approved, USD 27.53 a specified risk refusal), `custom_balances` for selectable balances, and `custom_chargeback_rXX` for an ACH return reason. The chargeback simulation first reports `Authorised`; its Chargeback stage starts after capture and settlement, with a `CHARGEBACK` webhook. TEST mimics live redirect but cannot simulate every refusal. These examples are simulator behavior, not live outcome guarantees. See raw lines 127–176.
- Live acceptance requires adding the method in live Customer Area **and** waiting for partner Plaid registration of the merchant account with participating banks. The page says registration takes up to one business week **from Plaid starting the process**, shoppers cannot connect during it, and a `paymentMethod.created` webhook announces when live acceptance can begin. This 2026-09-15 snapshot does not establish current registration or eligibility. See raw lines 178–182.

### Detail locators · 2026-09-15

- Sessions/Advanced version and Support prerequisites; v6/v5 Component setup: raw lines 21–45 and 67–97.
- Session versus payment country-code tables: raw lines 47–65.
- Redirect/outcome delegation and ACH capture risk: raw lines 99–113.
- Recurring tokenization and permission recommendation: raw lines 115–125.
- TEST payment and chargeback simulations: raw lines 127–176.
- Live Customer Area, Plaid registration and readiness webhook: raw lines 178–182.

### Related · 2026-09-15

- [[adyen-online-payments]] — Web Components integration context.
- [[adyen-payment-capture]] — asynchronous capture boundary.
- [[adyen-tokenization]] — linked general recurring-token workflow.
- [[source-adyen-docs-payment-methods-pay-by-bank-us]] — method overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/pay-by-bank-us/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/pay-by-bank-us/web-component/2026-09-15|Pay by Bank US Web Component, captured 2026-09-15]]

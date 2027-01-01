---
title: "Adyen Docs: Raw acquirer responses"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/raw-acquirer-responses"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/raw-acquirer-responses/2026-12-27.md"
  - "adyen/docs/development-resources/raw-acquirer-responses/2026-09-15.md"
tags: [adyen, online-payments, raw-acquirer-responses, refusal-reasons, response-codes]
---

## Overview

Adyen’s online payments guide explains raw acquirer responses for declines, cancellations and modification failures. Adyen maps failed transactions to a resultCode of Refused or Cancelled and a refusalReason. Interpret the full response alongside the provider, operation and Customer Area journal type. A provider HTTP status or journal entry alone cannot establish settlement (lines 21–38, 94, 260, 554–561).

## Key takeaways

To receive additionalData.refusalReasonRaw on declines, switch to the merchant account in Customer Area, select Raw acquirer result under Developers → Additional data and save. Numeric refusalCodeRaw is available only for Visa and Mastercard through Adyen’s own acquiring platform. Raw text can change without notice. Never expose raw details to shoppers. For checkout in Japan, Adyen recommends displaying domesticShopperAdvice when the issuer supplies an error (lines 44–84, 442–458).

Mastercard issuers may supply additionalData.merchantAdviceCode for approved or refused payments. Adyen returns it automatically when supplied. Codes 03 and 21 direct merchants not to retry and warn of possible fees. Other codes specify delays (lines 521–545).

Select the PayPal table by API migration status (lines 751–822). PayTo’s same-details retry guidance applies only to payments (lines 824–875). Wero explicitly permits payment retries for two specified authorization failures (lines 987–1000).

> [!warning] Contradiction
> Conflict. On 2026-09-15, PayTo payment-AG07 described a closed customer account and was marked No for retry with the same payment details (lines 852–862). On 2026-12-27, it describes a generic debit failure, possibly caused by insufficient funds, and is marked Yes. Closed-account payment-AC05 remains No (lines 857–868). December adds agreement-AG03 for an unsupported payee account type, agreement-AM12 for a missing amount or maximum amount, and agreement-AM14 for an amount exceeding the customer’s account limit. It labels the existing ZPAGR04, ZPAGR14 and ZPAGR15 checks as validation errors (2026-09-15 lines 824–846, 2026-12-27 lines 826–851). December adds four payment rows marked No for an unknown error, an inactive agreement, an amount above the agreement maximum and an unsupported debtor institution. The payment should not be retried with unchanged details, and the issue requires correction before retry (2026-09-15 lines 848–866, 2026-12-27 lines 853–875). December also adds Wero responses with two explicit payment retry cases (2026-09-15 lines 969–982, 2026-12-27 lines 978–1006). Afterpay’s 30-second timeout remains an Error. Neither capture records an explicit Cancel action or directs a retry for that response (2026-09-15 line 178, 2026-12-27 line 180).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen development-resources catalog, last modified 2024-10-16 and captured 2026-09-15, explains common raw responses for online payment declines, cancellations and related modification failures. Schemes and issuers can change raw text; Adyen maps failed-transaction raw responses to normalized `resultCode` and `refusalReason`. The tables also show last Customer Area journal type and, for some providers, API error codes or HTTP statuses. A raw code, journal label, HTTP status, normalized refusal and final payment outcome are different layers. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- For online payments, enable **Raw acquirer result** under merchant-account **Developers → Additional data** to receive `additionalData.refusalReasonRaw` on declines. `refusalCodeRaw`, the numeric portion, is available only for Visa and Mastercard on Adyen's own acquiring platform. The example raw `51 : Insufficient funds/over credit limit` maps to normalized `refusalReason=Not enough balance` and `resultCode=Refused`. Do not expose raw response details to shoppers because of misuse risk. See raw lines 19–82.
- The Visa/Mastercard table contains network- and context-specific meanings. Code `65` is both withdrawal-count limit and Mastercard authentication-required soft decline; `70` differs for Mastercard contact issuer and Visa PIN data; `82` differs by network; `91` appears as both Refused and Error. `85` can be an authorized zero-value verification. Interpret a code with network, full raw text and journal context, not as a universal outcome. See raw lines 90–150. Similar code strings mean different things in Discover, Mexico and other network/provider sections.
- Retry guidance is **row and provider specific**. Visa/Mastercard raw codes can inform a merchant's own Visa excessive-retry-fee handling (raw 84–88), while Mastercard Merchant Advice Codes (MACs) are a separate `additionalData.merchantAdviceCode` field that some issuers return automatically for approved or refused payments. The MAC table ranges from no-retry `03`/`21` to prescribed delayed retries `02`/`24`–`30`; an unknown MAC gives no actionable advice. See raw lines 519–543. Do not turn a general timeout or insufficient-funds label into a universal retry permission.
- Cash App Pay's listed errors are provider `errors[].code` values with payment/payout-processing categories and HTTP 400, not general Adyen HTTP or card-network refusal codes. The table distinguishes permanent declines from conditionally retryable merchant-state errors and correctable amount/currency/refund requests. PayTo's payment table explicitly labels retriable with the **same payment details**, whereas its agreement-refusal table has no such column. See raw lines 256–286 and 822–866.
- The catalog extends beyond simple initial card refusals: Klarna includes pending, authorized, expired offer and pre-authorization-token cases; Alipay, PayPal, Swish, Ratepay and other sections include capture/refund failures or asynchronous provider states. PayPal is split between traffic moved to a newer API and traffic still on an older API; an error-code lookup must select the applicable table. See raw lines 182–209, 491–518, 749–821 and 885–967.

### Important qualifications · 2026-09-15

- This is an **online payments** guide; it separately points to Terminal API raw responses for in-person integration (raw 19–36, 978–982). Individual catalog rows can still describe POS-specific circumstances, such as Alipay merchant cancellation and its `TRADE_NOT_EXIST` online/POS split (raw 190–194). Preserve each row's stated context.
- The general rule not to show **raw response details** to shoppers (raw 42–43) has a distinct Japan-specific field: the page recommends showing `additionalData.domesticShopperAdvice` on a Japanese checkout, alongside `domesticRefusalReasonRaw` diagnostics (raw 440–472). Do not substitute the raw diagnostic for that shopper-advice text.
- Some rows are internally awkward or contingent: Visa/Mastercard `00` has journal `Authorised` yet describes later cancellation (raw 92); MB WAY generic refusal/timeout rows say a shopper-completed app payment may still settle (raw 552–559); Swish `No response from ACM` appears under Refused and Error (raw 956, 964). Treat the table as a diagnostic snapshot, not a complete or timeless truth table.
- The wording of a raw response can change without notice, and this snapshot does not prove current network rules, account configuration, or an individual payment's final state (raw 23–29, 40–43).

### Detail locators · 2026-09-15

- Online requirements, receiving fields, normalization example and shopper-data warning: raw lines 19–82.
- Visa/Mastercard common responses and Adyen for Platforms validation: raw lines 84–163.
- Accel, Afterpay, Alipay/AlipayHK, American Express and BLIK: raw lines 165–254.
- Cash App Pay provider codes/HTTP 400, Diners, Discover and GoPay: raw lines 256–420.
- GrabPay, Japan domestic issuer advice, KCP and Klarna: raw lines 422–518.
- Mastercard Merchant Advice Codes, MB WAY, Mexico and Nyce: raw lines 519–695.
- Oney, Czech/Poland/Slovakia online banking, Pay by Bank US: raw lines 697–747.
- PayPal newer versus older API, PayTo agreement/payment retriability, Pix refund codes: raw lines 749–883.
- Ratepay, SEPA Direct Debit, Star, Swish and TWINT: raw lines 885–976.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payment architecture and source routes.
- [[source-adyen-docs-development-resources-overview-response-handling]] — separate overview of HTTP request, raw response, normalized refusal and payment-result layers.
- [[source-adyen-docs-development-resources-refusal-reasons]] — normalized refusal reasons and result-code handling.
- [[source-adyen-docs-development-resources-raw-acquirer-responses-visa-integrity-fees]] — separate Visa retry-fee category mapping.

## Raw Sources

- [[raw/adyen/docs/development-resources/raw-acquirer-responses/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/raw-acquirer-responses/2026-09-15|Raw acquirer responses, 2026-09-15 capture]]

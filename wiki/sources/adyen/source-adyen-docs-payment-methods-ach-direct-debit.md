---
title: "ACH Direct Debit overview"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/ach-direct-debit"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/ach-direct-debit/2026-12-27.md"
  - "adyen/docs/payment-methods/ach-direct-debit/2026-09-15.md"
tags: [adyen, ach-direct-debit, bank-debit, mandates, chargebacks, refunds, online-payments]
---

## Overview

The December 27, 2026 ACH Direct Debit overview covers USD online payments in the US and Puerto Rico. Merchants need a registered US business entity. ACH supports recurring and one-off payments, though Adyen discourages one-off use because of chargeback risk. Separate captures are supported, but partial and multiple partial captures are unavailable (lines 23–33).

## Key takeaways

Nacha requires consumer bank account validation. For B2B payments, have business customers ask their banks to allow Adyen ID 8263863381 to avoid R29. Merchants using Adyen top-ups must also allow 2638633811 at their own bank (lines 35–45).

Obtain a signed customer mandate before either payment type. Use CCD for business accounts, PPD for written consumer authorization and WEB for online or mobile consumer authorization. Components and Drop-in handle the SEC code automatically. API-only merchants specify it (lines 47–63).

ACH lacks real-time authorization. Chargebacks cannot be defended. Retry depends on the reason code (lines 65–74). Refunds require settlement and the Merchant allow bank-refund role. Initiation has no set deadline, but Adyen delays refunds for three days after settlement (lines 76–82).

For outdated routing error 1063_201, ask the shopper for a FedACH-verified update. Terminal returns trigger an Adyen-wide account block. Use changed details for a new payment or seek Support review with bank evidence of permanent resolution (lines 84–139).

> [!info] Documentation changes
> On 2026-09-15, lines 39–45 identified 8263863381 for business customers to allow at their banks. On 2026-12-27, lines 39–45 retain that payment ID and add 2638633811 for merchants using Adyen top-ups to allow at their own bank. The September refund section gave no initiation deadline (2026-09-15, lines 76–80). December explicitly says there is no set deadline and retains settlement, the refund role, the three-day delay and cancellation if the customer initiates a chargeback after the refund request within that period (2026-12-27, lines 76–82). September covered blocked-account error 1063_101 and listed R13 for an invalid routing number (2026-09-15, lines 82–109). December retains both and separately documents outdated routing error 1063_201. AdyenACH checks a daily SWIFT feed and does not automatically replace outdated numbers as legacy BOA did. Ask the shopper for a FedACH-verified replacement (2026-12-27, lines 84–120). The captures do not date the migration or establish that 1063_201 alone triggers a block.

## Related

- [[adyen]] · [[adyen-online-payments]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen ACH Direct Debit overview describes US-network bank debits for online payments, including entity eligibility, consumer validation, B2B bank allowlisting, SEC codes, signed mandates, chargebacks, refund timing, and blocked-account recovery. It is an overview with links to Web, native, API-only and Pay by Link routes; it does not itself prove account activation or a successful debit. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The page describes ACH Direct Debit as used in the **US and Puerto Rico**, processed via the ACH network, while requiring the accepting merchant to have a **registered business entity in the United States**. Its capability table is a 2026-09-15 snapshot: PR/US, USD, Direct flow; it marks recurring, refunds, partial/multiple partial refunds, separate captures and chargebacks supported, but partial/multiple partial captures unsupported. These marks are not current account or bank coverage proof. See raw lines 23–33.
- Both one-off and recurring payments are supported, but Adyen **does not recommend one-off ACH Direct Debit** because of chargeback risk. ACH cannot give real-time authorization; insufficient funds may reverse a transaction, and the page says consumers can dispute up to **two years after settlement** on unauthorized or revoked-authorization grounds. Do not treat an initial authorization state as irrevocable funds. See raw lines 27–29 and 65–74.
- For **consumer** accounts, the page says Nacha requires bank-account validation and points to Adyen's giact flow. For **B2B** accounts, merchants should have business customers allowlist Adyen's ACH Company ID `8263863381`; otherwise an unknown-entity transaction can return as **R29**. These are distinct consumer-validation and business-bank-permission conditions. See raw lines 35–45.
- Every ACH payment needs a correct **SEC code** identifying its authorization type: CCD for B2B, PPD for consumer authorization obtained in writing, and WEB for consumer online/mobile authorization. A mismatch can lead to chargeback. Components and Drop-in handle the SEC code automatically; API-only integrations must specify it. This is separate from Nacha's **customer mandate** requirement before one-off or recurring initiation: the signed authorization describes the account, transaction type/frequency/amount and revocation information. See raw lines 47–63.
- Reversals produce a settlement-report credit/debit pair and a `CHARGEBACK` webhook with `chargebackReasonCode`. ACH Direct Debit chargebacks **cannot be defended**; a retry may be allowed depending on reason code. This page delegates detailed reason-code, process and testing guidance to the ACH chargebacks child page. [[adyen-risk-management]] See raw lines 65–74.
- Refunds require a **settled payment** and the `Merchant allow bank-refund` role, via Customer Area or API. Adyen delays the refund for **three days after settlement**; if a chargeback begins within that period, the refund request is automatically canceled and a `CHARGEBACK` webhook follows. See raw lines 76–80.
- Adyen says terminal bank-account returns/rejections can create an **Adyen-wide block** for that bank account across merchants/platforms. A subsequent attempt fails immediately with Customer Area code `1063_101` or `CAPTURE_FAILED`; listed triggers are R02, R03, R04, R12, R13, R14, R15, R20 and R34. If details have changed, a new payment can use updated details; otherwise unblock requires a permanently resolved issue, official bank documentation and Support review. Do not infer that a merchant can self-unblock or that all failed ACH attempts trigger the list. See raw lines 82–128.

### Detail locators · 2026-09-15

- ACH geography, US business entity, one-off warning and capability table: raw lines 23–33.
- Consumer validation, B2B Company ID and R29: raw lines 35–45.
- SEC code types, integration responsibility and signed mandate: raw lines 47–63.
- Reversal/chargeback signals and nondefensibility: raw lines 65–74.
- Settled-only refunds, role and three-day cancellation overlap: raw lines 76–80.
- Adyen-wide blocklist, return codes and documented unblock options: raw lines 82–128.
- Web, iOS, Android, Flutter, API-only and Pay by Link guide choices: raw lines 130–166.

### Related · 2026-09-15

- [[adyen-online-payments]] — main online-bank-debit route.
- [[adyen-risk-management]] — chargeback and blocked-account outcomes.
- [[adyen-payment-capture]] — general capture context; method table limits are on this page.
- [[source-adyen-docs-risk-management-chargeback-guidelines-ach-chargebacks]] — ACH reason-code and dispute guide.

## Raw Sources

- [[raw/adyen/docs/payment-methods/ach-direct-debit/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/ach-direct-debit/2026-09-15|ACH Direct Debit overview, captured 2026-09-15]]

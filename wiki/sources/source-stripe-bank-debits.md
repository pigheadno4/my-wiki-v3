---
title: "Stripe: Bank Debits"
type: source
date_ingested: 2026-05-02
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bank-debits"
raw_files:
  - "stripe-changelog-clover-2025-12-15-expected-debit-date-on-charges-2026-11-07.md"
  - "stripe-changelog-acacia-2025-02-24-target-date-2026-11-07.md"
  - "stripe-payments-bank-debits-2026-11-07.md"
  - "stripe-bank-debits-2025.md"
tags: [stripe, bank-debits, ach, bacs, sepa, au-becs, nz-becs, acss, mandates]
---

## Overview

[[stripe]] describes bank debits as mandate-authorized pulls from a customer's bank account for one-time or recurring purchases. A customer supplies bank details and permission to debit; some bank-debit flows may verify the account with microdeposits or bank login. Traditional bank-debit confirmation can take several business days, and the page says these methods **might not** fit immediate delivery or dispute-sensitive businesses because **some** methods favor the customer in disputes. Mandate consent or account verification is not a completed payment or payout. [May raw lines 8-23; November raw lines 9-24]

The product matrix has a **combined** Instant Bank Payments or ACH Direct Debit row, while the API matrix separately names ACH Direct Debit as `us_bank_account`. The combined product label does not make Link [[stripe-instant-bank-payments]] an ACH API enum or give it ACH's delayed-confirmation, capture or redirect behavior. The dedicated May 2026 Link Instant Bank Payments guide instead describes immediate confirmation and manual capture support. [May overview raw lines 29-31, 44-47; November overview raw lines 30-32, 45-47; [[source-stripe-instant-bank-payments]]]

## Dated Mobile Payment Element conflict

In the **May 2, 2026** overview, the combined Instant Bank Payments-or-ACH product row marked Mobile Payment Element **supported**. The **November 7, 2026** overview marks that same combined row **unsupported**; its other product marks remain aligned. A dedicated **May 8, 2026** Instant Bank Payments guide separately lists Mobile Payment Element as supported. Because the overview row joins two methods, the captures do not identify whether the change concerns ACH, Link Instant Bank Payments, both, or a specific client route. This is a documentation disagreement, not evidence of a tested runtime removal or a merchant's current entitlement. See [[source-stripe-instant-bank-payments]] and [[stripe-instant-bank-payments]] for the dedicated dated claim. [May overview raw line 31; November overview raw line 32; dedicated May IBP raw lines 119-129]

## Product and API scope

| API table method | Enum | SetupIntent in API table | Other qualification |
| --- | --- | --- | --- |
| ACH Direct Debit | `us_bank_account` | Supported | Combined with Link IBP **only** in the product table |
| Bacs Direct Debit | `bacs_debit` | Unsupported mark | Checkout setup mode can create a SetupIntent; PaymentIntent confirmation requires a mandate from a Stripe-owned flow |
| Australia BECS Direct Debit | `au_becs_debit` | Supported | — |
| New Zealand BECS Direct Debit | `nz_bank_account` | Supported | — |
| Canadian pre-authorized debit | `acss_debit` | Supported | No Payment Links or Mobile Payment Element; Checkout subscription mode and deferred-intent path excluded |
| SEPA Direct Debit | `sepa_debit` | Supported | — |

All six **API-table** rows mark PaymentIntents and `setup_future_usage` supported, manual capture unsupported and redirect “No”; the shared footnote qualifies `setup_future_usage` modes by method and notes that a confirmation may require `return_url`. These six marks are not a separate Link Instant Bank Payments API contract. The product matrix marks Express Checkout Element unsupported for all listed bank-debit rows. For Bacs, the Payment Element cannot create SetupIntents, but Checkout setup mode can; Bacs PaymentIntent confirmation requires a Mandate collected through Checkout, Payment Element or Payment Links. Canadian PADs also exclude Elements with Checkout Sessions API and deferred intent creation. A product checkmark does not establish a specific account's eligibility, collected mandate or successful debit. [May raw lines 29-53; November raw lines 30-54]

### February 2025 Acacia bank debit target date

In `2025-02-24.acacia`, Stripe describes `target_date` as a way to schedule pulling funds from a bank account 3 to 15 days ahead. The release names ACH, SEPA, Bacs, AU BECS, and Canadian pre-authorized debits, with corresponding REST `payment_method_options` branches `us_bank_account`, `sepa_debit`, `bacs_debit`, `au_becs_debit`, and `acss_debit`. The REST rows enumerate those five branches. The broader bank debit table above includes NZ BECS for other API capabilities. The dated target-date rows do not establish this parameter for NZ BECS or Link Instant Bank Payments. (Changelog raw lines 5–13, 17–21 and 63–70.)

The prose describes Checkout Session Create and [[source-stripe-api-checkout-sessions-update|Update]], and PaymentIntent Create and Update. The REST change row explicitly lists Checkout Session Create and its object, PaymentIntent Create, Update and [[source-stripe-api-payment-intents-confirm|Confirm]], and the [[source-stripe-api-payment-intents-object|PaymentIntent object]]. It does not enumerate Checkout Session Update, so the prose and listed schema have different scopes. `target_date` schedules the requested debit. The release gives no guarantee of confirmation, settlement or payout on that date. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 9–21.)

### December 2025 Clover expected bank debit date fields

The December 15, 2025 Clover note adds `payment_method_details.<method>.expected_debit_date` on the [[source-stripe-api-charges-object#Detail locators|Charge]]. It covers `acss_debit`, `au_becs_debit`, `bacs_debit`, `nz_bank_account`, `sepa_debit`, and `us_bank_account`. The field is an expected customer bank debit date in `YYYY-MM-DD` form, or null when the date cannot be determined. Stripe says the date can appear in API responses and `charge.updated`, `charge.succeeded` and `charge.failed` events when determinable. The field differs from the February scheduling input above and supplies no actual debit, settlement, or payout date. (December changelog lines 9–17.)

The REST and SDK change tables list all six branches on Charge, [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]], and [[source-stripe-api-payment-record-object#Overview|Payment Record]]. The prose names only the Charge events, with no corresponding record event rule, calculation formula, or delivery order. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. See [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]]. (Lines 21–78.)

## Migration and provenance

The overview recommends that existing Sources, Tokens or Bank Accounts API bank-debit integrations follow the ACH-specific or general guide toward Payment Intents. This is advice, not evidence that any integration has migrated. The November external flow SVG, Bacs link path, Canadian quickstart link, table spacing and italics are presentation or navigation changes; the mandate and API rows remain substantively aligned with May. [May raw lines 55-60; November raw lines 56-61; collection diff lines 3-66]

## Related

- [[stripe-instant-bank-payments]] — Link method with separate confirmation, capture and dated mobile support evidence
- [[source-stripe-instant-bank-payments]] — dedicated May 2026 Link Instant Bank Payments capture

## Raw Sources

- [[raw/stripe-changelog-clover-2025-12-15-expected-debit-date-on-charges-2026-11-07|December 15, 2025 Clover expected bank debit date fields changelog]]
- [[raw/stripe-changelog-acacia-2025-02-24-target-date-2026-11-07|February 2025 Acacia bank debit target date changelog]]
- [[raw/stripe-payments-bank-debits-2026-11-07|2026-11-07 full bank-debits overview]] — 61 lines; combined-row Mobile Payment Element mark
- [[raw/stripe-bank-debits-2025|2026-05-02 bank-debits overview]] — 60 lines; earlier combined-row mobile mark and unchanged method API caveats

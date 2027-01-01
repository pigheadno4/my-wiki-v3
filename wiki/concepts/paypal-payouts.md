---
title: "PayPal Payouts"
type: concept
category: technology
tags: [paypal, payouts, disbursements, mass-payments, standard-payouts, advanced-payouts]
---

## PayPal Payouts

PayPal Payouts is a product for sending money to multiple recipients simultaneously — vendors, gig workers, affiliates, or anyone requiring mass disbursements. It comes in two tiers: Standard and Advanced.

## Two Tiers

### Standard Payouts

- Requires manual access approval from PayPal (sandbox available while pending)
- Single payout program; self-serve once approved
- Recipients identified by email, phone number, or PayPal ID
- Funded from PayPal balance
- Integration options: API, Large Batch (DropZone SFTP), Payouts Web (browser upload)
- The [[paypal-payouts-standard|November 2025 Standard guide]] describes 96 countries and 24 currencies. Country-specific permissions depend on the feature table below.
- Venmo payouts are US-only and USD-only. Venmo notifications are mobile-only and require a US mobile number.
- Currency flexibility: automatic conversion for some currencies; others require manual balance transfer

### Advanced Payouts

- Enterprise-grade, personalized onboarding
- Multiple payout programs under one integration
- Additional payment rails: bank/debit card, prepaid/virtual card, eGift card, check, cash at pickup
- Drop-in UI or embedded pay portal integration
- 240+ countries, 50+ currencies
- 1099 tax reporting, detailed payee/transaction reporting, multilingual payee support

## Fees

Sender pays at transaction time. The April 2026 fees guide says fees vary by sending country. For percentage pricing, it gives a typical variable rate of 2% and says domestic and international caps typically differ. The April [[source-paypal-payouts-overview|product overview]] says the maximum fee depends on the payment currency and also describes flat-rate pricing for Payouts API senders. The default individual limit is USD 20,000 or its local equivalent. For higher-value payments, contact your account representative or Customer Service. Batch total: unlimited. Funding account must hold payout amount + fees.

## Payment Processing

After successful processing, existing PayPal or Venmo account holders can receive payments instantly. An unconfirmed recipient email can leave payments unclaimed even for account holders. Unclaimed payments expire after 30 days and PayPal returns the funds. See [[source-paypal-portal-payouts-faqs]] and [[source-paypal-portal-payouts-troubleshooting]]. Item-level `transaction_status` values (9, via API): SUCCESS, FAILED, PENDING, UNCLAIMED, RETURNED, ONHOLD, BLOCKED, REFUNDED, REVERSED (web-upload only). For `FAILED` items PayPal does not deduct funds from the sender. `RETURNED` means PayPal has returned the funds after cancellation or failure to claim the payout.

For a wrong email or phone number, the sender can cancel an `UNCLAIMED` item through the Business dashboard or `POST /v1/payments/payouts-item/{id}/cancel`, then issue a corrected payout. The example returns `RETURNED`. Once claimed, the sender cannot cancel the item and PayPal cannot reverse the addressing error. See [[source-paypal-portal-payouts-use-payouts-cancel-reverse-payouts]].

**API rate limit**: 400 POST requests/minute (`RATE_LIMIT_REACHED` = HTTP 429).

The exact REST-contract baseline at `90e8041` confirms four Payouts 1.9 operations: create a batch, retrieve a batch, retrieve an item, and cancel an unclaimed item. Its recipient wallet enum includes PayPal and Venmo. Contract presence does not establish account approval or regional availability. See [[source-github-paypal-rest-api-specifications]].

## Country Support

The [[paypal-payouts-country-feature|April 16, 2026 table]] contains 93 country or region rows across four tiers. Merchants cannot send payouts from India or Mexico. PayPal account holders there can receive and withdraw funds. Colombia and Monaco: cross-border only. China uses country code `C2` (not `CN`).

## Currency Conversion

The [[paypal-payouts-currency-conversion|April 16, 2026 guide]] lists 21 automatic conversion currencies and identifies HUF, JPY and TWD as zero-digit currencies. Exclusions: China, India, South Korea, Taiwan, Thailand, Turkey (no conversion); 15 Caribbean and 17 Latin American destinations where payout currency conversion is unavailable. Senders can pay in USD and recipients can withdraw locally through their banks. Restrictions: Brazil (BRL in-country only), Malaysia (MYR between Malaysian users only).

> [!warning] Contradiction between conversion lists
> The [[paypal-payouts-countries-features-2025|April 17, 2026 table]] lists 20 currencies and omits TWD. Its omission does not establish a change in eligibility. The April 16 table includes TWD. Both captures list Taiwan among conversion exclusions. Check the destination separately.

## Webhooks (11 events)

3 batch-level (`PAYMENT.PAYOUTSBATCH.*`): DENIED, PROCESSING, SUCCESS. 8 item-level (`PAYMENT.PAYOUTS-ITEM.*`): BLOCKED, CANCELED, FAILED, HELD, REFUNDED, RETURNED, SUCCEEDED, UNCLAIMED. **Batch webhooks contain no item info** — use HATEOAS links for item details.

## REST SDK

Available in Java and Python (docs.paypal.ai 2026 — PHP and .NET covered in older SDK page only). Java version bumped to `1.1.1` in 2026 docs. Handles OAuth 2.0 automatically. Install: `pip install paypal-payouts-sdk` (Python), Maven `com.paypal.sdk:payouts-sdk:1.1.1` (Java).

## Venmo Payouts

The sender includes a note that appears in the recipient’s Venmo feed. The [[source-paypal-portal-payouts-use-payouts-venmo|December Venmo guide]] lists `PHONE`, `EMAIL` and `USER_HANDLE` for API recipients and shows `Venmo` for the wallet. The [[source-paypal-portal-api-payouts|API guide]] gives conflicting instructions on handles. The [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui|Web UI]] and [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer|large-batch]] field tables specify a US mobile number or handle, although the Web UI example uses email. The large-batch validation table conflicts with the `PAYOUT_VENMO` row instruction. Check the channel and file format before submitting.

## Assisted Account Creation (AAC)

Log in with PayPal for Payouts — lets customers authenticate via PayPal; merchant receives payer ID + email. **Payer IDs are the most reliable recipient identifier.** Requires account manager enablement. Works with all 3 integration methods.

## API Integration (Standard)

- **Endpoint**: `POST /v1/payments/payouts`
- **Max 15,000 items per call**
- **One currency per batch** — separate call per currency
- The December API guide lists `EMAIL`, `PHONE`, `PAYPAL_ID` and `USER_HANDLE` for `recipient_type`. An item can override the batch type. The Venmo instructions conflict between `USER_HANDLE` alone and `PHONE`, `EMAIL` or `USER_HANDLE`.
- The December instructions show `PayPal` as the default `recipient_wallet` and `Venmo` for Venmo payouts. The July Standard API guide uses `VENMO` and instructs senders to include a US mobile number and a note.
- Response includes `payout_batch_id`; poll for item-level status

## Payouts Web (Browser)

- Max **5,000 payments** per file; enable via account manager
- 10-column CSV uploaded through PayPal UI (Money → Send Money → Make a Mass Payment)
- Note to recipient: max 400 chars (required for Venmo)
- 30-day duplicate detection; hold on full amount + fees until Processed

## Large Batch (SFTP)

Large-batch SFTP to PayPal DropZone supports more than 15,000 payouts in one file. The July guide describes unlimited recipients and parts of up to 500,000 records. The [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer|December guide]] describes processing in sections without stating those limits. Both guides identify a separate sandbox item limit.

- Sandbox: `dropzone.es-ext.paypalcorp.com:22`; Production: `dropzone.paypal.com:22`
- UTF-8 CSV file in a single currency
- Acknowledgment: ACK (pass) / NACK (fail) / DUPS (duplicate filename)
- Reports: Part File (per chunk) → Out/Interim (all complete) → Final (31 days later)
- Unclaimed payouts returned to sender after **30 days**

## Idempotency & Deduplication

- Retry 5xx failures with same `PayPal-Request-Id` header
- Two simultaneous requests with same header → first processed, second rejected
- `sender_batch_id` dedup window: **30 days** — duplicate rejected with HATEOAS link to original
- Safe to retry 5xx with same `sender_batch_id`

## Use Cases

- Marketplace seller disbursements
- Gig economy worker payments
- Affiliate or referral payouts
- Insurance claim disbursements
- Survey or research participant payments

## Key Players

- [[paypal]] — Payouts product owner

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-api-payouts]] - 2026-12-26 · PayPal Payouts API v1 guide for creating and tracking batches, checking individual outcomes and retrying server errors with the same `sender_batch_id` within 30 days, with conflicting recipient type guidance for US-only Venmo payouts
- [[source-paypal-portal-api-payouts-customize]] - 2026-12-26 · PayPal Payouts API customization guide covering supported-currency conversion with fees, REST v1 batch detail filters, 30-day duplicate batch rejection and reuse of the original `sender_batch_id` and `PayPal-Request-Id` on HTTP `5xx` retries
- [[source-paypal-portal-api-payouts-test-go-live]] - 2026-12-26 · PayPal Payouts API v1 sandbox simulations and live deployment, including case-sensitive test values, item failures within successful batches and GET requests to investigate payout failures after receiving a webhook
- [[source-paypal-portal-payouts-use-payouts-cancel-reverse-payouts]] - 2026-12-26 · PayPal Payouts cancellation through the Business dashboard or v1 API for `UNCLAIMED` items only, with cancellation and reissue for incorrect recipient details because PayPal cannot reverse payments sent to the wrong email address or phone number
- [[source-paypal-portal-payouts-use-payouts-customize-customize-web-ui]] - 2026-12-26 · PayPal Payouts Web UI guide to uploading one file per supported payout currency and enabling Business account approvals that prevent creators from approving their own payouts
- [[source-paypal-portal-payouts-use-payouts-overview]] - 2026-12-26 · PayPal Payouts overview covering sender access, sandbox testing during review, balance and fee requirements, and recipient claims through PayPal or Venmo, with Venmo limited to US payouts in USD and mobile-only notifications requiring a US mobile number
- [[source-paypal-portal-payouts-use-payouts-plan-your-integration]] - 2026-12-26 · PayPal Payouts integration guide comparing manual Web UI uploads, large-batch SFTP transfers to DropZone and REST API automation by payout volume and technical needs, with PayPal and Venmo payout methods
- [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer]] - 2026-12-26 · PayPal Payouts large-batch DropZone SFTP guide for funded Business accounts covering sandbox and live uploads, conflicting PayPal and Venmo file validation rules, deprecated Venmo Holler URL, acknowledgment and payment status reports
- [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui]] - 2026-12-26 · PayPal Payouts Web UI guide for funded Business accounts covering single-currency CSV uploads of up to 5,000 payments, Venmo identifier and note rules, the deprecated Holler URL and required approval when a payout approval flow is configured
- [[source-paypal-portal-payouts-use-payouts-set-up]] - 2026-12-26 · PayPal Payouts setup for Web UI uploads, DropZone SFTP and API sandbox testing, with Business account verification, a separate live activation request and balance funding
- [[source-paypal-portal-payouts-use-payouts-venmo]] - 2026-12-26 · US-only Venmo payouts in USD through the Payouts API, Payouts Web and DropZone, with channel-specific recipient identifiers and a PayPal default for blank Web wallet cells
- [[source-paypal-portal-payouts-use-payouts-view-transactions]] - 2026-12-26 · PayPal Payouts reports and transaction logs for Business accounts, including large-batch SFTP stage reports and the settlements and transaction details reports that require PayPal enablement and exclude declined payments

### Earlier entries

- [[source-paypal-portal-payouts-faqs]] - 2026-12-26 · PayPal Payouts FAQ covering sender fees, the default USD 20,000 individual payment limit, tracking, missing payments and cancellation of unclaimed payments only, with automatic expiry and return of funds after 30 days
- [[source-paypal-portal-payouts-overview]] - 2026-12-26 · Compare PayPal Payouts for a single program with self-serve onboarding and Enterprise Payouts with Hyperwallet for multiple programs through one integration and personalized onboarding
- [[source-paypal-portal-payouts-troubleshooting]] - 2026-12-26 · Payout troubleshooting for senders, including corrected email resubmission, missing notifications and the 30-day unclaimed-funds exception to reversal limits for incorrect email addresses or mobile numbers in uploaded files

- [[source-paypal-payouts-overview]] — Standard vs Advanced feature comparison, country/currency coverage, all integration guides, error codes, reporting, AAC
- [[source-github-paypal-rest-api-specifications]] — exact-SHA Payouts 1.9 operation and schema contract

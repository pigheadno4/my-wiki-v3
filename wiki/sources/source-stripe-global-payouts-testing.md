---
title: "November 2026 Stripe Global Payouts testing"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/testing"
raw_files:
  - "stripe-global-payouts-testing-2026-12-29.md"
  - "stripe-global-payouts-testing-2026-11-07.md"
tags: [stripe, global-payouts, sandbox, money-management]
---

## December 29, 2026 · Test payouts

Stripe’s December 29, 2026 guide shows how to test Global Payouts funding, recipient verification and payout outcomes without moving real money or affecting the live account. Enable payouts in each sandbox, fund its financial account and use that sandbox’s secret key and objects.

- For UK Confirmation of Payee tests, acknowledge unavailable results on affected failure accounts before sending. Australian payout failure numbers do not affect verification results. Match test names exactly, including capitalization and spacing.
- The crypto wallet public preview covers US businesses outside New York. API integrators must check recipient capability and payout method eligibility with the sandbox key. Select the documented network and address together. Wallet risk review tests use USDC on Base.

November 7, 2026 specified a restricted live key. December 29, 2026 describes a limited-permission secret key, adds the **Send payouts to recipients** template and directs readers to add missing permissions before creation. The five permissions and full-access live key exclusion remain unchanged (November lines 15–21, December lines 15–23). The funding examples update `2026-10-28.preview` to `2026-12-16.preview` and revise ID placeholders without changing the credit instructions (November lines 64–118, December lines 66–120). December adds country and US debit card fixtures, UK and Australian Confirmation of Payee tests, and crypto wallet payout and review scenarios (November lines 153–1267, 1803–1816, December lines 155–1465, 1656–1683, 2032–2056). For US account `000666666662`, the documented OutboundPayment and OutboundTransfer state changes from `pending` to `processing`. PayoutIntent remains `processing` (November line 1229, December line 1374).

Evidence — [[raw/stripe-global-payouts-testing-2026-12-29|Test payouts, December 29]] · December 29 lines 9–45, 97–141, 1365–1465, 1656–1711 and 2032–2062.

Related — [[stripe]] · [[stripe-global-payouts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Global Payouts testing

The November 7, 2026 guide uses a sandbox to test Global Payouts without moving real money or affecting the live account. Use the sandbox's secret key and objects from that same sandbox. Activate Global Payouts individually in each sandbox. Full-access secret keys do not work in live mode for these APIs. For a standard live integration, the restricted key needs Money Management Financial Accounts **Read** and Recipient Configuration, Money Management Payout Methods, Money Management Outbound Payments and Money Management Payout Intents **Write** (raw lines 5–43).

### Fund the sandbox

See the [Treasury Add funds guide](https://docs.stripe.com/treasury/add-funds.md) for the funding options referenced below (raw lines 45–47 and 120–135).

- Simulate receiving an external bank transfer with the Dashboard sandbox shortcut or use the sandbox Financial Account and a bank-account Financial Address. Call `POST /v2/money_management/test_helpers/financial_addresses/{id}/credit` with that address ID, amount and `network=ach` for USD or `network=fps` for GBP (raw lines 45–107).
- Pulling funds through the linked test bank account is US-only. Select the default unverified test account in the sandbox, finish verification with the provided placeholder, then follow the pull-funds flow. A separate option transfers from the Stripe Payments balance after creating a test charge that bypasses the pending balance (raw lines 120–135).

The guide's `2026-10-28.preview` request uses the namespaced path. Its illustrative response shows `object=financial_address_credit_simulation`, `status=accepted` and `livemode=false` (raw lines 95–118). The September preview migration separately documents the new namespaced type `v2.money_management.financial_address_credit_simulation` ([[raw/stripe-changelog-endive-2026-09-30-moves-financial-address-test-helper-endpoints-to-the-money-management-namespace-2026-11-07|changelog capture]], raw lines 9–26 and 144–151). The standalone `2026-10-28.endive` Credit API fixture shows the namespaced type, `status=accepted` and `livemode=true`, although its prose and error table scope the helper to a sandbox ([[raw/stripe-api-v2-money-management-financial-addresses-credit-2026-11-07|Credit API capture]], raw lines 5–32 and 63–80). Acceptance in these samples leaves completed credit and runtime response behavior unverified.

### Test recipient payout methods

After activating and funding the sandbox, [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation|create a recipient and payout method]] and use the country-specific test credentials in the captured tables (raw lines 137–151, 153–1252 and 1462–1465). Map account number or IBAN, routing or sort code, and branch or institution number to `payout_method_data.bank_account.account_number`, `.routing_number` and `.branch_number` respectively. The guide provides success and failure fixtures and limits card support to non-prepaid debit cards (raw lines 137–162 and 1254–1456).

The US bank table includes ACH, RTP and Fedwire success, blocked methods and unavailable instant-delivery or preferred-network cases. Its return and failure scenarios map to `returned` or `failed` for OutboundPayment and OutboundTransfer, and to `requires_action` with `next_action.type=handle_failure` for PayoutIntent. Another fixture labels the former resources `pending` and the PayoutIntent `processing` (raw lines 1220–1230).

### Simulate payout risk review

Use a method enabled for your account and complete any required recipient verification. The guide recommends same-currency bank payouts to isolate review outcomes. Inspect the OutboundPayment directly or via the PayoutIntent's `latest_payout.outbound_payment` (raw lines 1458–1484).

- A pre-creation rejection returns `outbound_payment_cannot_be_processed` and creates no OutboundPayment.
- A held OutboundPayment starts in `processing` with `status_details.processing.reason=under_review`. Approval resumes processing. Rejection changes it to `failed` with `status_details.failed.reason=review_rejected`.
- Immediate reviews resolve asynchronously and might finish before retrieval. The guide offers roughly 24-hour scenarios for inspecting the hold. Its separate phone-number Pix fixtures require a Brazilian recipient and a BRL payout (raw lines 1467–1484 and 1805–1816).

The simulated review outcomes do not predict live review decisions. For live payout guidance, see [[source-stripe-global-payouts-manage-payouts#Risk rejection and holds|Risk rejection and holds]] (raw lines 1458–1471).

### Test recipient emails

For email on posting, allow the communication preference and enable email on the individual payout. The API setting is `recipient_notification.setting=configured`. In a sandbox Stripe only delivers to an email belonging to a sandbox user. The guide separates this delivery rule from payout completion (raw lines 1818–1822).

## Related Pages

- [[stripe]] and [[stripe-index#Money Management Outbound Payments API (v2)|Money Management v2 Outbound Payments index]]
- [[source-stripe-api-v2-money-management-financial-addresses-credit#Simulate a Sandbox credit|Financial Address Credit helper]] and [[source-stripe-api-v2-money-management-financial-addresses-credit#September 2026 preview Financial Address test-helper namespace migration|its September 2026 preview migration]]
- [[source-stripe-api-v2-money-management-outbound-payments-object#Payment state and Transaction effects|Outbound Payment states and Transaction effects]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#November 2026 Connect cross-border and Global Payouts comparison|Global Payouts and Connect comparison]]

## Raw Sources

- [[raw/stripe-global-payouts-testing-2026-12-29|December 29, 2026 · Test payouts]]

- [[raw/stripe-global-payouts-testing-2026-11-07|November 2026 Global Payouts sandbox guide]]

---
title: "Stripe — The Balance object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/balance/balance_object"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-adds-risk-reserved-balance-to-the-balances-api-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-payments-field-optional-for-update-balance-settings-2026-11-07.md"
  - "stripe-api-balance-balance-object-2026-11-07.md"
tags: [stripe, balances, payouts, connect, issuing, api-v1]
---

## Summary

Stripe's November 7, 2026 object reference defines the `balance` response. `available` covers funds available for transfers or payouts, and `pending` covers funds that are not yet available. The reference documents per-currency and per-payment-type balances through the entries and their `source_types` breakdowns (raw lines 42–46 and 60–61).

- [[source-stripe-api-payouts-create]] — Create a Payout with the available balance and permitted source type.

## Other balance fields

- `connect_reserved` contains funds held due to negative balances on connected accounts where `account.controller.requirement_collection` is `application`, including Custom accounts. It is nullable and has currency and source-type detail (raw lines 48–49).
- `instant_available` is nullable and tracks funds eligible for Instant Payouts. See [[source-stripe-payouts-instant#Funds Eligibility (`instant_available` balance)|the Instant Payouts eligibility guide]] for its detailed conditions (raw lines 51–52).
- `issuing` is the nullable balance for spending on Issued Cards (raw lines 54–55).
- `refund_and_dispute_prefunding` is nullable and covers funds for future refunds, disputes, or a negative balance (raw lines 63–64).

- [[raw/stripe-changelog-basil-2025-05-28-add-refund-and-dispute-prefunding-to-balances-2026-11-07]] — May Basil Balance response refund_and_dispute_prefunding addition.

The illustrative response is test-mode and includes `available`, `pending` and `connect_reserved`. See raw lines 9–38 for the sample and 40–64 for the attributes.

- [[source-stripe-api-reserve-hold-create]] — Separate Reserve Hold creation API. The `connect_reserved` field above describes the balance scope.

- [[source-stripe-api-reserve-plan-object]] — Reserve Plan lifecycle states, funds-release scope and distinct Plan object fields.

- [[source-stripe-connect-account-balances#November 2026 Connect account balances]] — Dated Connect guide for platform and connected account balances.

### March 2026 preview risk-reserved balances

The March 25, 2026 preview changelog adds the `risk_reserved` hash to the Balance response to help track and reconcile funds held in reserve. Its `available` and `pending` amounts both describe reserved funds. The top-level Balance `available` above describes funds available for transfers or payouts. `connect_reserved` and `refund_and_dispute_prefunding` retain their separate scopes.

The REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The capture leaves the full nested schema, account eligibility, null and omission behavior, reserve calculations, and release timing unspecified. See the distinct [[source-stripe-api-reserve-hold-create|Reserve Hold Create]] and [[source-stripe-api-reserve-plan-object|Reserve Plan object]] routes and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Related Pages

- [[stripe]]
- [[stripe-payouts]]
- [[source-stripe-api-balance]] — Balance endpoint and event overview
- [[source-stripe-payouts-minimum-balance]] — minimum-balance configuration
- [[source-stripe-payouts-reconciliation]] — BalanceTransaction-based reconciliation
- [[stripe-balance-pay]] — separate payment method

## September 2025 preview Balance Settings payments optionality

The September 30, 2025 preview changes the top-level `payments` request field on Balance Settings Update from required to optional. Stripe says it can be omitted when irrelevant to the integration. The change covers Balance Settings Update, a separate resource and operation from the Balance response above. The release gives no behavior for `payments=null`, an empty request, or response-field omission. See [[source-stripe-payouts-minimum-balance#Platforms and connected accounts|connected-account payout minimums]] for a workflow that supplies `payments` settings.

The Update reference query and direct API upgrade use `2025-09-30.preview`, while the inline field URL uses `api-version=2025-09-30.clover`. The release lists SDK binding changes for Ruby, Python, PHP, Java, and Node.js, and says the Go and .NET SDKs are unaffected.

## Related raw API references

- [[raw/stripe-api-balance-balance-retrieve-2026-11-07|Retrieve a Balance]]
- [[raw/stripe-api-balance-settings-2026-11-07|Balance Settings API]]

- [[source-stripe-payouts#July 2025 preview Balance Settings settlement timing rename]] — 2025-07-30.preview reference. Accounts v2 preview settlement delay rename and separate payout authority.

- [[source-stripe-payouts-minimum-balance#August 2025 preview Balance Settings payments wrapper]] — 2025-08-27.preview reference. Dated Balance Settings payments wrapper and operation scope.

- [[source-stripe-payouts#May 2026 Dahlia automatic transfer rules]] — 2026-05-27.dahlia reference. Dated automatic transfer rules in Balance Settings and separate payout timing.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-risk-reserved-balance-to-the-balances-api-2026-11-07|March 2026 preview risk-reserved balances changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-payments-field-optional-for-update-balance-settings-2026-11-07|September 30, 2025 preview Balance Settings payments optionality changelog]]
- [[raw/stripe-api-balance-balance-object-2026-11-07|Stripe Balance object reference, captured 2026-11-07]]

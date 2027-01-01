---
title: "Stripe — Instant Payouts for Dashboard Users"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/instant-payouts-with-advance-funding"
raw_files:
  - "stripe-payouts-instant-payouts-banks-2026-12-29.md"
  - "stripe-payouts-instant-payouts-2026-12-29.md"
  - "stripe-payouts-instant-payouts-with-advance-funding-2026-11-07.md"
  - "stripe-payouts-instant-payouts-2026-11-07.md"
  - "stripe-payouts-instant-payouts-banks-2026-11-07.md"
  - "stripe-payouts-instant-2026.md"
  - "stripe-payouts-instant-banks-2026.md"
  - "stripe-payouts-instant-advance-funding-2026.md"
tags: [stripe, payouts, instant-payouts, liquidity, debit-card, api, daily-limit]
---

## December 29, 2026 · Institution support for Instant Payouts

The December 29, 2026 Stripe directory directs eligible users to select their account country to check institution support for Instant Payouts. The capture provides 37 country links, including Monaco, without the individual institution tables.

Only listed institutions support Instant Payouts, and payouts must use the local currency. A Canadian business must receive CAD, for example. The guide limits EU coverage to supported countries and invites businesses interested in other countries to notify Stripe. The country links alone cannot establish support for a particular debit card or bank account. (L9–15, L17–91)

On November 7, 2026, the overview and other-country notice referred to the European Union and omitted Monaco, although the directory already included a Monaco Accounts section (L9, L7963–7967, L8639–8641). On December 29, 2026, both passages explicitly name Monaco and specify supported European Union countries (L9, L13–15, L65). November included institution tables distinguishing all or some cards and accounts and country-specific rail guidance (L17–21, L5672–5676, L6569–6582, L6797, L7233). December provides country links instead (L17–91). Both retain user eligibility, local currency and the listed-institution restriction (both L9–11). The edits establish neither a rollout date nor changes to individual institutions or payment rails.

Evidence — [[raw/stripe-payouts-instant-payouts-banks-2026-12-29|Institution support for Instant Payouts, December 29]] · L7–11 for institution lookup, eligibility and currency. Other countries, L13–15. Available countries, L17–91, including Monaco at L65.

## December 29, 2026 · Instant Payouts for Stripe Dashboard users

The December 29, 2026 Dashboard guide distinguishes an omitted `instant_available` field for users who are not yet eligible from an `amount` of zero for eligible users without eligible funds. Stripe calculates the amount across the entire balance, and eligible users can request an Instant Payout at any time, with funds typically settling within 30 minutes.

- Check eligibility in the Dashboard. New users aren’t immediately eligible. With a positive eligible balance, use **Balances → Pay out**, add an eligible destination if prompted and review the payout. The mobile app requires eligibility for both the app and Instant Payouts. Platforms offering payouts to users have separate Connect guidance. (L9–11, L62–75, L135–139, L195–203, L209–221)
- For API requests, check `instant_available` in the Balances API response before reading `amount`. Create the payout with `method=instant` and an eligible debit card or bank account ID as `destination`. The balance response alone does not confirm a payout. (L77–133)
- Completed card payments, including cards used through Link, can qualify immediately. ACH and SEPA debits must fully settle. Only supported methods and local Instant Payout currencies qualify, within a payout schedule window of roughly six business days. Multi-currency settlement is unsupported. Stripe withholds pending recovery debits and Capital loan repayments, pre-deducts the fee and caps the balance at the remaining daily allowance. (L15–19, L160–169)
- Currency-specific transaction limits apply alongside a maximum of 10 Instant Payouts per day and a separate daily amount limit shown in the Dashboard. Requests count on the request date. Romania resets at midnight Bucharest time and other EU countries at midnight Paris time. (L141–158, L171–193)

On November 7, 2026, the guide said users who were not yet eligible saw `amount` of zero (L122). On December 29, 2026, it says their response omits `instant_available` and reserves zero for eligible users with no eligible funds (L122). November grouped the EU under midnight Paris time (L141–152). December specifies midnight Bucharest time for Romania and retains Paris time for other EU countries (L141–153). December also makes the whole-balance calculation and treatment of card payments through Link explicit while retaining the card completion and bank debit settlement rules (November L19, L159–168, December L19, L160–169). The edits do not establish a service rollout date or an API version change.

Evidence — [[raw/stripe-payouts-instant-payouts-2026-12-29|Instant Payouts for Stripe Dashboard users, December 29]] · Request an Instant Payout → API, L77–133, especially L122. Eligibility and daily volume limits, L135–158. Funds eligibility, L160–169. Minimum and maximum amounts, L171–193. Manage payout methods, L195–207.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payouts/instant-payouts-with-advance-funding

The November 7, 2026 guide explained how Stripe used pending balances to fund Instant Payouts exceeding the available balance, tracked the resulting balance transactions and handled failures, cancellations and existing deficits.

- Stripe allocated `advance_funding` debits by the original availability date of the pending funds. In the example with zero available funds, a USD 40 payout drew USD 25 from T+1 and USD 15 from T+2. One `advance` credited USD 40 to the available balance. (L13–29)
- If the payout failed or was canceled, Stripe created offsetting transactions for the corresponding `advance` and `advance_funding` entries. The failure example restored USD 25 to T+1 and USD 15 to T+2 and deducted USD 40 from the available balance. (L31–37)
- With a negative available balance, Stripe funded only the requested payout amount and left the existing deficit unchanged. It drew from future dates with a positive cumulative balance. In the example, the cumulative balance was negative USD 5 on T+1 and positive USD 25 on T+2, so the USD 10 payout drew from T+2, preserving earlier funds for recovery. (L39–52)
- To reconcile the funding entries, the guide instructed users to export a date range from **Balances > All activity** and match the balance history CSV’s `source` column to the Instant Payout token. The curl example used `GET /v1/balance_transactions` with `source=po_123` as a query parameter. The May 8, 2024 example illustrated two pending funding debits, an available advance credit and an available payout debit. Its amounts, dates and statuses were illustrative. (L54–149)

> [!warning] Contradiction
> The payouts concept says failed or canceled Instant Payouts reverse all transactions. The November guide specifically documented offsetting entries for the corresponding `advance` and `advance_funding` transactions. It did not establish that every linked transaction reverses. (L31–37)

## Summary

The May 11 and [November 7, 2026 Dashboard user guides](https://docs.stripe.com/payouts/instant-payouts) from [[stripe]] list the same 36 account countries. Eligible Dashboard users can request an Instant Payout at any time, including weekends and holidays, with funds typically settling at the payout destination within 30 minutes. Funds left in the balance follow the standard payout schedule.

## Key Details

- **Account and balance**: Check individual eligibility in the Dashboard. New users are ineligible immediately after joining. Requests require a positive eligible balance and a configured, eligible payout destination.
- **Request paths**: Use **Pay out** in the Balances Dashboard, the mobile Dashboard app if eligible for both, or the Payouts API.
- **Daily limits**: Up to 10 Instant Payouts per day and a separate account-specific daily maximum amount shown in the Dashboard. Each payout counts toward the day it was requested, even if it arrives on a subsequent day. Reset times depend on the account region.
- **Currencies**: Instant Payouts cannot use multi-currency settlement.
- **Fee**: The November guide says Stripe charges a fee per payout and pre-deducts it from the eligible balance shown. It omits the May 11, 2026 rates of 1% for CA, EU, UK, SG, NO, HK and MY, and 1.5% for US, AU, NZ and AE.

## Funds Eligibility (`instant_available` balance)

The Balances API reports eligible funds before any payout is requested. A completed card charge can count immediately, including funds pending in the payout schedule window, while ACH and SEPA debits count only after full settlement. The balance covers supported payment methods and local Instant Payout currencies. It includes only funds that become available within roughly six business days, based on the payout schedule.

Stripe caps the amount at the remaining daily allowance and pre-deducts the fee. Stripe withholds pending recovery debits and Stripe Capital repayments to prevent negative balances. A positive `instant_available` amount identifies funds eligible to be paid out and does not indicate that a payout has started or arrived.

## API

Read `instant_available` using the Balances API, then request the payout with `method: 'instant'` and the ID of an eligible debit card or bank account as the destination. The May guide shows Node.js and the November guide shows curl with the same request semantics. Both use a debit card in the creation example.

```js
// Check balance
const balance = await stripe.balance.retrieve();
// balance.instant_available[0].amount

// Create instant payout using an eligible debit card or bank account ID
await stripe.payouts.create({
  amount: 50,
  currency: 'usd',
  method: 'instant',
  destination: eligibleDestinationId,
});
```

- [[source-stripe-api-payouts-create]] — Payout Create API method and source-type fields.

## Payout Methods by Country

Both dated Dashboard guides group eligible external destinations as follows.

- **US, GB, Euro Area, SE, DK, AU, SG** — debit card or eligible bank account
- **CA, CZ, HU, NO, PL, RO, NZ, MY, AE** — debit card only
- **HK** — eligible bank accounts only

## Institution and rail directory

The [institution-support directory](https://docs.stripe.com/payouts/instant-payouts-banks) captured on May 11 and November 7, 2026 covers multiple countries. Eligible Stripe users select the country and destination type and use the local currency. Check whether the applicable table lists all or some debit cards or accounts. The Canadian table covers Visa or PLUS debit cards. UK bank accounts must use Faster Payments, and the directory links the Pay.UK sort-code checker. Applicable European account sections say banks *should* support receiving SEPA Instant Payments and point to the European Payments Council register.

Both snapshots list some exact US display names under both All and Some within the same destination type. First Bank and First National Bank have conflicting debit-card rows. Bank of America N.A., Citibank Fsb, Wells Fargo Bank and Wells Fargo Bank NA have conflicting account rows. A display-name match alone does not identify the institution or establish eligibility for the specific card or account.

The November 7 United States account table adds Lead Bank as “Some accounts.” In the Germany debit-card table, N26 GMBH changes from “All debit cards” in May to “Some debit cards” in November. Use the two dated directories below for the exact listings.

## Minimum and Maximum Transaction Amounts

US USD 0.50–9,999, CA CAD 0.60–9,999, GB GBP 0.40–9,999, Euro Area EUR 0.40–9,999, AU AUD 0.50–9,999, SG SGD 0.50–9,999, HK HKD 5–9,999, NZ NZD 0.50–9,999, MY MYR 2–9,999 and AE AED 2–9,999. The table also lists CZ CZK 10–99,999, DK DKK 5–9,999, HU HUF 200–999,999, NO NOK 5–9,999, PL PLN 2–9,999, RO RON 2–9,999 and SE SEK 5–9,999. Both captures list the same currency amounts.

## Related Pages

- [[stripe-payouts]] — Payouts concept and options comparison
- [[source-stripe-payouts-next-day]] — Next-Day Settlement is automatic and charges a monthly percentage of the previous month's accelerated charges. The November Next-Day guide gives no rate. Instant Payouts are on demand with a fee per payout.
- [Instant Payouts for Connect](https://docs.stripe.com/connect/instant-payouts) — separate guidance for marketplaces and platforms

- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts]] — Dated platform Instant Payouts route and availability scope.

- [[source-stripe-dashboard-mobile#November 2026 Stripe Dashboard mobile app]] — Stripe Dashboard mobile workflows and platform availability.

## Raw Sources

- [[raw/stripe-payouts-instant-payouts-banks-2026-12-29|December 29, 2026 · Institution support for Instant Payouts]]

- [[raw/stripe-payouts-instant-payouts-2026-12-29|December 29, 2026 · Instant Payouts for Stripe Dashboard users]]

- [[raw/stripe-payouts-instant-payouts-with-advance-funding-2026-11-07|payouts/instant-payouts-with-advance-funding · 2026-11-07]]

- [[raw/stripe-payouts-instant-payouts-2026-11-07|November 7, 2026 Instant Payouts guide]]
- [[raw/stripe-payouts-instant-payouts-banks-2026-11-07|November 7, 2026 institution directory]] — exact multicountry debit-card, bank-account and rail lookup
- [[raw/stripe-payouts-instant-2026|May 11, 2026 Dashboard user guide]] — Instant Payouts, eligibility and payout methods
- [[raw/stripe-payouts-instant-banks-2026|May 11, 2026 institution directory]] — historical multicountry debit-card, bank-account and rail lookup
- [[raw/stripe-payouts-instant-advance-funding-2026|May 11, 2026 advance-funding guide]] — advance/advance_funding/payout balance transactions, negative balance recovery, multi-day alignment

---
title: "Stripe — Customized Start of Day"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/customized-start-of-day"
raw_files:
  - "stripe-payouts-customized-start-of-day-2026-12-29.md"
  - "stripe-connect-customized-start-of-day-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-custom-start-of-day-2026-11-07.md"
  - "stripe-payouts-customized-start-of-day-2026-11-07.md"
  - "stripe-payouts-start-of-day-2026.md"
tags: [stripe, payouts, start-of-day, timezone, apac, reconciliation]
---

## December 29, 2026 · Customized start of day

Set a local-day cutoff to group payments into automatic payouts for reconciliation. Stripe's December 29, 2026 guide gives midnight UTC as the default, with local midnight for some APAC users.

- The guide lists AU, HK, ID, IN, JP, MY, NZ, SG and TH and offers an email request for preview access. Connected accounts without full Dashboard access or under platform control use the platform cutoff, which the platform can customize for connected accounts in certain countries.
- In **Settings** → **Linked accounts and payouts** → **Settlement and transfer rules** → **Start of day**, choose an allowed local time, usually between midnight and morning. The change takes effect at the new cutoff. Existing transactions retain their original payout grouping and timing.

On November 7, 2026, Stripe described the default as local midnight with unspecified exceptions for some APAC users and listed PH (lines 15–30). On December 29, 2026, Stripe described the default as midnight UTC, specified local midnight for some APAC users and omitted PH (lines 15–29). The omission alone does not establish withdrawal of service. Both captures retain the same Dashboard steps, effective-time rule and treatment of existing transactions (November 7 lines 48–54, December 29 lines 47–54).

Evidence — [[raw/stripe-payouts-customized-start-of-day-2026-12-29|Customized start of day, December 29]] · December 29, 2026 lines 9–15, Feature availability lines 17–33 and Change start of day lines 43–54.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Customized start of day sets the local-day cutoff Stripe uses to group payments into automatic payouts for reconciliation. The Singapore example groups payments across successive midnight SGT cutoffs or successive 06:00 SGT cutoffs, depending on the configured start time.

## Default cutoff and availability

- The November 7, 2026 guide describes the default as midnight in the user's time zone, with exceptions for some APAC users. Stripe usually allows a local cutoff between midnight and morning.
- The direct guide lists AU, HK, ID, IN, JP, MY, NZ, PH, SG and TH. It also offers an email request to join the preview. The form leaves the geographic scope, eligibility and access decisions unspecified.
- A connected account without access to the full Stripe Dashboard or under platform control uses the platform's cutoff. Stripe links to the [Connect customized start-of-day guide](https://docs.stripe.com/connect/customized-start-of-day) for platform customization in certain countries. That companion guide lists AU, HK, ID, IN, JP, MY, NZ, SG and TH and documents a private preview for US connected accounts. The scope of that preview is specific to connected accounts.

- [[source-stripe-payouts-start-of-day#November 2026 Connect customized start of day]] — Dated Connect Dashboard payout cutoff and capability configuration.

## Dashboard setup and effect on payout grouping

1. Open **Settings** → **Linked accounts and payouts** → [**Settlement and transfer rules**](https://dashboard.stripe.com/settings/settlement).
2. In **Start of day**, select the preferred cutoff. The change takes effect at the new cutoff. Changing the cutoff at 07:00 SGT to 00:00 SGT takes 17 hours in Stripe's example.

Each original transaction retains the payout settings and timing in effect when it was created. In Stripe's example, USD 500 each attributed to UTC Monday and Tuesday keep their original grouping and process the following Monday and Tuesday after a Wednesday change to Singapore time. New payments after the change use the new settings. In the New York illustration, a daily automatic payout with four-business-day timing groups Monday's midnight-to-midnight ET sales into one payout that arrives before the end of Friday. Those assumptions govern the timing illustration.

### May 2026 Dahlia API custom start of day

The May 27, 2026 Dahlia release lets platforms set an eligible connected account’s daily cutoff for payment availability and automatic payout grouping. Stripe describes connected accounts as previously inheriting their platform’s cutoff. For a supported connected account, send the `payments.settlement_timing.start_of_day` hash in Balance Settings Update. The REST table also lists the returned field on the Balance Settings object. The direct API upgrade uses `Stripe-Version: 2026-05-27.dahlia`.

The release limits availability to connected accounts in certain countries and links to the Connect guide for details. It leaves the hash members, reset behavior, and exact payout arrival unspecified. See [[source-stripe-payouts#Schedule and settlement timing|payout scheduling and settlement timing]] for the related grouping and settlement rules.

### November 2026 Connect customized start of day

The [November 7, 2026 Connect guide](https://docs.stripe.com/connect/customized-start-of-day) describes a local cutoff for grouping automatic payouts. A connected account defaults to its platform's cutoff and can use its own local cutoff when eligible. The guide lists AU, HK, ID, IN, JP, MY, NZ, SG and TH, with a separate US private preview. Listed Australian local zones allow 00:00–04:00. The other listed local zones allow 00:00–10:00. Each listed `Etc/UTC` entry allows 00:00 only. See the raw tables for exact zone IDs. There is no US timezone table in this capture (Connect raw lines 9–107).

Update Balance Settings in connected-account context. The cURL request to `/v1/balance_settings` sends `Stripe-Account` and `payments[settlement_timing][start_of_day]` with `timezone`, `hour` and `minutes`. It illustrates `Australia/Sydney` at 04:00 without an explicit API version header. The separately versioned Dahlia release above is a different capture. The example does not establish arbitrary minute values or reset behavior (Connect raw lines 109–119).

The cutoff changes at the newly specified time and may shorten the transition day. Existing balances retain their prior grouping, and the settings in effect at the original transaction still apply to its payout. New payments follow the new cutoff. This changes payout grouping and gives no actual bank arrival result (Connect raw lines 122–126).

## May 2026 capture

The May 11, 2026 guide described the default as UTC midnight with some APAC exceptions and listed the same direct markets. It said Express and Custom accounts used one common cutoff chosen by the platform. It directed users to **Settings** → **Business** → **Bank accounts and currencies** → **Start of day**. Both captures describe the effective-time and original-transaction payout rules.

## Related Pages

- [[stripe-payouts]] — automatic payouts and reconciliation
- [[stripe]] — provider overview

## Raw Sources

- [[raw/stripe-payouts-customized-start-of-day-2026-12-29|December 29, 2026 · Customized start of day]]

- [[raw/stripe-connect-customized-start-of-day-2026-11-07|Connect customized start of day, captured 2026-11-07]]
- [[raw/stripe-changelog-dahlia-2026-05-27-custom-start-of-day-2026-11-07|May 2026 custom connected-account start of day changelog]]
- [[raw/stripe-payouts-customized-start-of-day-2026-11-07]] — full November 7 capture
- [[stripe-payouts-start-of-day-2026]] — full May 11 capture with two Dashboard screenshots

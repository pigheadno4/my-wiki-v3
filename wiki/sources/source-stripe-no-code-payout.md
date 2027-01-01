---
title: "Stripe — Pay Out to People Without Code"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/payout"
raw_files:
  - "stripe-no-code-payout-2026-12-29.md"
  - "stripe-no-code-payout-2026-11-07.md"
tags: [stripe, payouts]
---

## December 29, 2026 · Pay out to people

Settlement timing for bank or wire transfers that fund future refunds and disputes or repay a platform’s negative balance depends on the transfer method and region. The no-code Connect guide also explains how a platform can fund its payments balance and pay sellers or service providers through the Dashboard without processing payments through Stripe.

- The guide requires a Stripe account and a configured Connect platform. Only platform account administrators with two-factor authentication enabled can add funds (lines 9–10 and 18–25).
- The US example uses Express connected accounts with the `transfers` capability. Each onboarding link applies to one account. After the recipient completes onboarding and the platform adds funds, the platform can transfer funds to the connected account for daily rolling payouts by default (lines 14, 31, 45–53 and 94–96).
- With automatic payouts, funds added to the payments balance above the minimum balance go out in the next payout (line 16).
- For bank transfers, Stripe creates the top-up only after receiving the funds. US platform ACH debit funding can take 5–6 business days to become available. The separate 1–2 business day interval covers the arrival of two microdeposits for bank account verification (lines 64–66, 78 and 86–88).

On November 7, 2026, the guide gave 1–2 business days for bank or wire transfer funds to become available for future refunds and disputes or repayment of a negative balance (line 90). On December 29, 2026, it replaced that interval with timing dependent on the transfer method and region (line 90). Both captures retain the separate verification microdeposit and US ACH debit timings (lines 64 and 86–88 in each).

Evidence — [[raw/stripe-no-code-payout-2026-12-29|Pay out to people, December 29]] · Add funds to your balance, lines 56–60. Verify your bank account, lines 62–66. Add funds, lines 69–78. Settlement timing, lines 84–90. Pay out to your user, lines 92–96.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide describes how a Connect platform can fund its Stripe balance and pay sellers or service providers through the Dashboard without processing payments through Stripe. The example uses a US platform and US Express connected accounts. The platform onboards each recipient, adds funds to its payments balance and transfers funds to the recipient’s connected account for scheduled payout.

## Key takeaways and detail locators

- **Platform setup** (Pay out to people, Prerequisites) — A Stripe account and configured Connect platform are required. Register the platform, verify and add business details, complete the platform profile and configure branding. Only team members with administrator access to the platform Stripe account and two-factor authentication enabled can add funds.
- **Recipient onboarding** (Create a connected account, Create a connected account link) — On the Dashboard’s **Connected accounts** page, choose **+Create**, select **Express** and the **transfers** capability, then click **Continue**. Share the onboarding link with the intended recipient. It applies only to the connected account just created. The guide flags Express restrictions and points to Custom accounts as an alternative to evaluate.
- **Automatic payouts** (Pay out to people, L16) — If the business uses automatic payouts, funds added to the payments balance above the minimum balance are paid out in the next payout. The platform can adjust its payout schedule and minimum balance in **Payout settings**.
- **Bank verification** (Verify your bank account) — On the first attempt to fund from an unverified bank account, confirm two Stripe microdeposits. They appear within 1–2 business days with the statement description `ACCTVERIFY`. Enter both amounts through the Dashboard’s **Balance** notification and click **Verify account**.
- **Platform funding** (Add funds to your balance, Add funds, View funds) — In **Balance**, click **Add to balance**, select **Payments balance**, enter the amount and choose a funding method if applicable. For a bank debit, verify the amount and click **Add funds**. For a bank or wire transfer, initiate the transfer through your bank using Stripe’s banking information. A bank-transfer top-up is created only when funds arrive. Review it under **Balance → Top-ups**.
- **Availability** (Settlement timing) — US platform funding by ACH debit can take 5–6 business days to become available in the Stripe balance. Platforms can ask Stripe Support for a faster settlement review, and Stripe might shorten settlement automatically. The separate 1–2 business day availability applies to bank or wire transfers for future refunds and disputes or repayment of a negative balance.
- **Transfer and payout** (Pay out to your user) — After the recipient completes onboarding and the platform adds funds, open the connected account’s details and click **Add funds** in **Balance** to transfer money from the platform. Funds accumulate in the connected account’s Stripe balance and pay out daily on a rolling basis by default. Use **Edit payout schedule** to change the frequency.

## Related

- [[stripe]]
- [[stripe-payouts]]

## Raw Sources

- [[raw/stripe-no-code-payout-2026-12-29|December 29, 2026 · Pay out to people]]

- [[raw/stripe-no-code-payout-2026-11-07|no-code/payout · 2026-11-07]]

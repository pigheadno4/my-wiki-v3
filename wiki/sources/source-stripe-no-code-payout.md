---
title: "Stripe — Pay Out to People Without Code"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/payout"
raw_files:
  - "stripe-no-code-payout-2026-11-07.md"
tags: [stripe, payouts]
---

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

- [[raw/stripe-no-code-payout-2026-11-07|no-code/payout · 2026-11-07]]

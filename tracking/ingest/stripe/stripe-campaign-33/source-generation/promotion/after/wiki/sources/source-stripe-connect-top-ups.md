---
title: "November 2026 Connect balance top-ups"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/top-ups"
raw_files:
  - "stripe-connect-top-ups-2026-11-07.md"
tags: [stripe, connect, top-ups]
---

## November 2026 Connect balance top-ups

A Connect platform can add money from a bank account to its [[stripe|Stripe]] Payments balance to fund connected-account transfers or payouts, cover future refunds or disputes, or repay a negative platform balance. Off-Stripe recipient funding is permitted in some configurations. A transfer or payout that failed for insufficient balance must be repeated after funding. With automatic payouts, amounts above the configured minimum go out in the next payout. [Funding scope and separate retries](../../raw/stripe-connect-top-ups-2026-11-07.md#L9-L18) · [Automatic payouts and funding purpose](../../raw/stripe-connect-top-ups-2026-11-07.md#L31-L48)

The November availability table lists general availability in the US, UK and Japan, and private preview in the EU, Canada, Australia and New Zealand. All markets require an approved platform profile after KYC. The platform and receiving account must be in the same market, or the recipient must have a Recipient service agreement. Only platform Administrators who have enabled two-factor authentication can add funds. [Market, approval and access requirements](../../raw/stripe-connect-top-ups-2026-11-07.md#L20-L40)

Use a verified bank account. The first Dashboard attempt from an unverified bank account requires confirming two `ACCTVERIFY` microdeposits, which the guide estimates appear within one to two business days. In Dashboard, select **Payments balance** and choose bank debit or send a bank transfer or wire through your bank using Stripe's details. For transfers, Stripe creates the Top-up object after it receives the funds. The v1 API example creates a Top-up directly. Once funds are available in the platform balance, use the API or Dashboard to transfer them to the connected account. [Account verification](../../raw/stripe-connect-top-ups-2026-11-07.md#L50-L56) · [Funding and transfer steps](../../raw/stripe-connect-top-ups-2026-11-07.md#L58-L89)

The timing table gives separate estimates by region and method. The US wire estimate is one to five days, ACH credit zero to two business days and ACH debit five days. Some methods may be unavailable after launch, and new users may initially wait longer than the estimates. Use the Connect sandbox guide for separate test cases. [Settlement estimates](../../raw/stripe-connect-top-ups-2026-11-07.md#L91-L112)

## Related Pages

- [[stripe-topups#Related routes]]
- [[source-stripe-api-topups]]
- [[source-stripe-connect-testing#Funding, payout and regional tests]]

## Raw Sources

- [[raw/stripe-connect-top-ups-2026-11-07|Connect balance top-ups, captured 2026-11-07]]

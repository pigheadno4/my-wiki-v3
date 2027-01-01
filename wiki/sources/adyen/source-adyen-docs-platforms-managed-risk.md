---
title: "Adyen · Adyen Managed Risk"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/managed-risk"
raw_files:
  - "adyen/docs/platforms/managed-risk/2026-12-27.md"
tags: [adyen, managed-risk, docs]
---

## Overview

Adyen Managed Risk lets you outsource financial risk associated with your platform users’ payment processing to Adyen. Adyen monitors and mitigates fraud and default risks and assumes responsibility for negative balances in users’ balance accounts (lines 19–21, 48–50).

## Key takeaways

You must have a platform model integration on Adyen for Platforms, use upfront verification for users and send split information for every transaction at payment capture. Split configuration profiles can send split information automatically at authorization. Managed Risk is incompatible with CashOut (lines 29–36).

Adyen may use onboarding and processing data to shorten or lengthen settlement periods, withhold a percentage of daily sales as a rolling reserve, suspend an account holder and their payouts, or decline refunds when the balance account has insufficient funds. Adyen reports account holder suspension through balancePlatform.accountHolder.updated (lines 41–46).

Adyen automatically performs periodic write-offs after a user’s balance account has remained negative for 180 days after their last captured payment. If a negative balance recurs after a previous write-off, Adyen writes it off the following day. The accounting process brings the negative balance to zero. balancePlatform.transfer.created signals initiation of the transfer to the user’s balance account, and balancePlatform.transfer.updated reports subsequent status changes. Look for “ManagedRisk negative balance write-off” in the webhook description field or the Description column of the Accounting Report and Statement Report (lines 50–59).

To receive updates, subscribe in the Customer Area to Configuration webhooks, Managed Risk webhooks, balancePlatform.balanceAccount.balance.block.released and Transfer webhooks (lines 32–35). After successful user onboarding, Adyen sends balancePlatform.managedRisk.settlementDelay.updated with data.reason set to paymentProcessingEnabled to notify you that it configured Managed Risk for the account holder. Each entry in data.configurations identifies the payment method and the settlement delay in days until funds become available in the user’s balance account. The three-day default and five-day ACH delays appear in a test example (lines 63–77, 79–105).

Viewing Managed Risk details in the Customer Area requires the Merchant admin or Merchant technical integrator role. Under Balances > Balance accounts, select the balance account ID. The Last Managed Risk event tile shows the latest event, and Balance risk events shows the last three by default. Select View all events for the full history in reverse chronological order (lines 30–31, 109–120).

> [!info] Scope and limitations
> The December 27 guide requires split information for all transactions at capture and also describes automatic submission at authorization through split configuration profiles. It does not specify whether authorization-time submission alone satisfies the capture requirement (line 36).

## Related

- [[adyen]] · [[adyen-managed-risk]]

## Raw Sources

- [[raw/adyen/docs/platforms/managed-risk/2026-12-27|December 27, 2026 snapshot]]

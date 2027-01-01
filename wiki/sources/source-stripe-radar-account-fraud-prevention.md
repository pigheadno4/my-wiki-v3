---
title: "Stripe — Radar account fraud prevention for Connect platforms"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/account-fraud-prevention"
raw_files:
  - "stripe-radar-account-fraud-prevention-2026-12-29.md"
  - "stripe-radar-account-fraud-prevention-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Account fraud prevention

Connect platforms can investigate Radar rule matches and reject or unreject connected accounts in the Dashboard. Rejection applies to the whole account, stops payment acceptance and blocks outgoing funds by default, while the account can still update its information.

- Viewing and acting on risk reviews requires the Connect Risk Analyst, Administrator or Super Administrator role. Platforms can temporarily dismiss a review for the matched rule, pause payments or payouts, request verification with the Stripe Identity add-on or set reserves. (L102–126, L150–168)
- For confirmed fraud, credit or terms-of-service risk, choose a rejection reason and click **Reject account**. Clear **Pause payouts** during rejection to allow withdrawal of the remaining balance subject to other payout restrictions. Refresh to confirm status. **Unreject account** removes only the platform’s rejection. Stripe restrictions and outstanding verification requirements remain. (L124–148)
- Private-preview Treasury transaction rules offer **Block** or **Review with optional hold**. A review match alone does not automatically block processing. (L44–47, L55–57)

On November 7, 2026, the guide described rejection as permanent disablement, made payout disabling optional and required Stripe Support for reversal (L124–144). On December 29, 2026, it documents account-wide rejection, a default payout pause with a remaining-balance withdrawal option and Dashboard reversal limited to the platform’s rejection. It replaces `fraud_card_casher` and `fraud_card_tester` with `fraud_payment_method_casher` and `fraud_payment_method_tester` (L124–148). Private-preview Treasury **Review** now includes an optional hold. Both captures say a review match can still process normally (November 7 and December 29, L44–47, L55–57).

Evidence — [[raw/stripe-radar-account-fraud-prevention-2026-12-29|Account fraud prevention, December 29]] · Reject a connected account, L128–148. Treasury transactions and Treasury transaction reviews (Private preview), L44–47 and L55–57. Permissions, L166–171.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Connect platforms could use Radar and the Stripe Dashboard to identify financially risky connected accounts, investigate rule matches, request identity verification, restrict account activity and manage reserves. It separately covered Treasury transaction reviews in private preview.

## Key takeaways and detail locators

- Stripe enabled connected account risk rules by default and flagged `highest` and `elevated` accounts for review. A score of 90 or higher indicated a loss probability of over 90%, while scores of 50–89 indicated 50%–89%. Scores and levels updated with each new event. (L22–33)
- Connected account rules could raise a review alone or also pause payouts. Platforms could filter matches by rule and risk level in the **Radar rule match** queue or Radar **Reviews** tab. Private-preview Treasury rules supported Block and Review. A Treasury review match could still process normally. (L37–57)
- The account details page showed balances, payment and payout enablement, status and required actions. The **Risk** tab included indicators, charts, recommended next steps and a history of reviews, actions and team notes. Explanations for `elevated` or `highest` risk could take up to 48 hours to appear after initial enablement. (L59–73, L88–100)
- Dispute and refund charts used the date each event occurred. The dispute count included multiple disputes on one transaction. Charted declines included only issuer declines and Radar blocks, excluding failed API calls even though those typically counted as failed payments. (L75–86)
- Viewing and acting on risk reviews required the Connect Risk Analyst, Administrator or Super Administrator role. Stripe emailed Connect Risk Analysts about `elevated` and `highest` accounts. Administrators could opt in under **highest risk accounts**. (L162–167)
- With the Stripe Identity add-on, platforms could request a government-issued identity document and selfie. They could set a time or lifetime-volume deadline and choose to pause payouts alone or both payouts and payments for noncompletion. Selecting **Immediately** under **Time limit** enforced the consequence immediately. Sending the request added the requirement and displayed a remediation link. (L102–111)
- Stripe sent a Dashboard alert and email to accounts with Stripe-hosted Dashboard access, or a banner alert for the Embedded Notifications Banner integration. Without either, Stripe sent no notification and the platform might need to provide the remediation link. A platform could also send account links automatically through its `account.updated` workflow. (L110–111, L169–177)
- **Actions required** showed request status. Completion triggered `account.updated` and populated **Verification attempts** with the result. For a failed check, the selected restrictions began after the time or volume limit elapsed. (L179–185)
- Platforms could pause payouts to hold funds or pause payments to stop new transactions. Dismissing a review applied temporarily to that account and the particular matched rule, allowing later reassessment. (L113–126, L146–148)
- The Dashboard guide described rejection as permanent disablement, with payments disabled and payouts optionally disabled. It listed seven reasons, including `fraud_card_casher` and `fraud_card_tester`, and directed operators to contact Stripe Support to reverse a rejection. The guide did not establish whether a Dashboard rejection qualified for the separate Connect Unreject API. (L124–144)
- **Reserve funds** opened reserve management, including holds, releases and planned release dates. A one-time hold retained an existing balance until a specified date. Fixed and rolling plans retained a percentage of future payments, releasing funds on a specified date or releasing each amount after a set number of days, respectively. (L150–160)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-account-fraud-prevention-2026-12-29|December 29, 2026 · Account fraud prevention]]

- [[raw/stripe-radar-account-fraud-prevention-2026-11-07|radar/account-fraud-prevention · 2026-11-07]]

<!-- Source URL: https://developer.paypal.com/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
title: Frequently Asked Questions
slug: >-
  /articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions/
createTime: '2025-04-02T00:42:56.341Z'
updateTime: '2025-04-08T11:08:38.725Z'
---



# Frequently Asked Questions

We know that managing chargebacks and fraud can be intimidating. Here are a few common questions about Visa and Mastercard's monitoring programs:


- [How do I know if I am in a monitoring program?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#how-do-i-know-if-i-am-in-a-monitoring-program)
- [What happens when my account enters a card brand monitoring program?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#what-happens-when-my-account-enters-a-card-brand-monitoring-program)
- [How is merchant activity identified?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#how-is-merchant-activity-identified)
- [How can I calculate my own chargeback ratios?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#how-can-i-calculate-my-own-chargeback-ratios)
- [DoWonchargebacks count against my chargeback ratio?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#do-won-chargebacks-count-against-my-chargeback-ratio)
- [Are pre-arbs and retrievals counted in my chargeback count?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#are-pre-arbs-and-retrievals-counted-in-my-chargeback-count)
- [If I issued a refund on this transaction does it still count toward my chargeback count?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#if-i-issued-a-refund-on-this-transaction-does-it-still-count-toward-my-chargeback-count)
- [Why are transactions processed in prior months included in the chargeback count for this month?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#why-are-transactions-processed-in-prior-months-included-in-the-chargeback-count-for-this-month)
- [What happens if I move from one threshold to another in a particular program?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#what-happens-if-i-move-from-one-threshold-to-another-in-a-particular-program)
- [What is reported fraud?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#what-is-reported-fraud)
- [What is a Visa 10.5 Dispute Reason Code?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#what-is-a-visa-10-5-dispute-reason-code)
- [Why do my numbers within Braintree vary from what the card brands reported in my identification?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#why-do-my-numbers-within-braintree-vary-from-what-the-card-brands-reported-in-my-identification)
- [Are the program fines included in my Braintree chargeback fee?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#are-the-program-fines-included-in-my-braintree-chargeback-fee)
- [Can I be assessed program fines when my account is below the thresholds?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#can-i-be-assessed-program-fines-when-my-account-is-below-the-thresholds)
- [Can I request the card brands monitor my activity differently than what is outlined here?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#can-i-request-the-card-brands-monitor-my-activity-differently-than-what-is-outlined-here)
- [How do I exit a card brand monitoring program?](/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions#how-do-i-exit-a-card-brand-monitoring-program)


#### How do I know if I am in a monitoring program?

If your account is provided through Braintree, our Disputes team will notify you if you’re ever identified in any card brand monitoring program. In fact, we do [proactive monitoring](https://www.braintreepayments.com/blog/understanding-chargeback-ratios-and-how-braintree-can-help-you-reduce-them/) to help in chargeback reduction and remediation. This team is a great resource for navigating and understanding these programs as well as their potential implications.


#### What happens when my account enters a card brand monitoring program?

When your account enters a program, our Disputes team will reach out and offer to schedule a call to review the program details. The goal of the call would be to share our analysis and advice, including chargeback ratios, chargeback drivers, mitigation strategies, and program requirements/timelines. Throughout the course of the program, we’ll monitor the account and keep you updated on chargeback standings, account standing, possible fines, and ratios.


#### How is merchant activity identified?


- **Visa**: merchant activity is identified by merchant descriptor
- **Mastercard**: merchant activity is identified by merchant account/MID


#### How are chargeback ratios calculated?

The formula for calculating your chargeback ratio is:


- **Visa**: count of chargebacks opened in a calendar month divided by the same month’s sales count (example: June chargebacks / June sales)
- **Mastercard**: count of chargebacks opened in a calendar month divided by the prior month’s sales count (example: June chargebacks / May sales)


#### How can I calculate my own chargeback ratios?

Estimated chargeback ratios can be calculated via the Braintree Control Panel by dividing the number of first chargebacks -- the initial chargeback received on a transaction that excludes second chargebacks or pre-arbitrations -- opened in a given month by the number of sales.


#### Do Won chargebacks count against my chargeback ratio?

Yes. Regardless of outcome, a chargeback is counted against your ratio.


#### Are pre-arbs and retrievals counted in my chargeback count?

No. Only first chargebacks count against your ratio.


#### If I issued a refund on this transaction does it still count toward my chargeback count?

Yes. If there is a chargeback against an already refunded transaction, it is counted against your ratio.


#### Why are transactions processed in prior months included in the chargeback count for this month?

Per card brand rules, chargebacks are counted in the month they are raised, not when the transaction was processed. Many times, chargebacks are raised in the months after a transaction was processed.


#### What happens if I move from one threshold to another in a particular program?

Your accounts will be assessed the applicable fines associated with the threshold and identification month in which you flagged. This means you could receive a fine for the High Excessive Chargeback Merchant threshold one month and the Excessive Chargeback Merchant threshold the following month, even though the Excessive Chargeback Merchant is a less severe threshold.


#### What is reported fraud?

Reported fraud refers to disputed transactions plus any other transactions that cardholders reported as fraudulent to their card-issuing bank, even if the bank chose to write off the transaction instead of disputing it with the merchant.


#### What is a Visa**10.5 Dispute Reason Code**?

A **10.5 Dispute Reason Code** is a code that refers to fraud disputes where the card issuer was permitted to dispute the fraudulent transaction on behalf of the cardholder. Your account becomes eligible for 10.5 Dispute Reason Codes when you are in the Visa Fraud Monitoring Program. [Check out this page](/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-fraud-monitoring-programs#violation-statuses) for more information.


#### Why do my numbers within Braintree vary from what the card brands reported in my identification?

Chargeback numbers displayed in the [Control Panel](/braintree/articles/control-panel/overview) are considered estimates, as these will differ from the card network's official figures due to multiple factors, including timing differences in reporting, auto-representation, and multiple merchant processors.


#### Are the program fines included in my Braintree chargeback fee?

No. Program fines issued by the card brands are supplemental fees which are not included in the chargeback fee.


#### Can I be assessed program fines when my account is below the thresholds?

No. Program fines can only be assessed when the account is over the thresholds and flagged in one of the program thresholds which carries non-compliance fine assessments.


#### Can I request the card brands monitor my activity differently than what is outlined here?

No. By choosing to process Visa and Mastercard credit and debit cards, you agree to their mandated rules and regulations.


#### How do I exit a card brand monitoring program?


- **Visa**:Unlike Visa’s previous programs, the VAMP does not require multiple consecutive months of compliance to exit. Merchants exit the program with one month of compliance.
- **Mastercard**: your merchant account must bebelowthe[Excessive Chargeback Program (ECP)](/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program)or[Excessive Fraud Merchant Program (EFM)](/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-fraud-merchant-program)thresholds for 3 consecutive months.

If you have any other questions regarding these programs, [Contact us](/braintree/help/ChargebackDisputeInfo).


---
title: "Adyen Financial Products"
type: concept
category: technology
tags: [adyen, financial-products, platforms, business-accounts, capital, issuing, payouts]
---

## Definition

The Financial Products landing page captured on September 15, 2026 groups four platform-facing offerings for users alongside payment processing: Business accounts for business-related incoming and outgoing third-party transfers, Capital (described there as financing with volume-linked daily repayment), virtual/physical business debit-card Issuing, and Payouts to accounts outside Adyen. This is an umbrella product family, not a selected architecture or a claim that one platform uses all four.

## Evidence boundary

The 2023-modified landing page captured 2026-09-15 supplies orientation and links, not product mechanics, country eligibility, licensing or legal role allocation, account/funds ownership, merchant-of-record identity, approval, transfer execution or bank receipt. Each child product guide owns its detailed prerequisites and lifecycle. The umbrella Payouts label should not be equated automatically with the separately documented legacy Online Payout API.

## December 27, 2026 guide revisions

> [!info] Documentation changes
> **Marketplace notices.** September 15 and December 27 require immediate notice within one to two business days for the specified cases. December explicitly directs marketplaces receiving a Security, Regulatory or Legal Complaint to complete the dedicated complaints template and email it to `complaintreports@adyen.com`. Raise the separately listed customer support circumstances through normal Adyen support. Notifications that can be made by API request, such as blocking or terminating an account, require no additional reporting. [[source-adyen-docs-marketplaces-compliance-financial-products-reporting-to-adyen]]

**UK platform communications.** In the specified issuing, Business accounts and Capital disclosures, September 15 named the London branch. December 27 names both the London and Manchester branches. December also limits the UK Capital row’s Consumer Credit Act disclosure to business loans and adds separate instructions for merchant cash advances. Check the specific product and communication before selecting wording. [[source-adyen-docs-platforms-compliance-financial-products-marketing-user-communication]]

> [!warning] Contradiction
> **UK account statements.** The UK Business accounts and Issuing tables change the issuer wording from the London branch in September to London and Manchester branches in December, retaining the London address. General prose still names Adyen N.V. The business account table marks the Amsterdam row across all three regions alongside separate US and UK rows. These passages do not establish a legal transfer or its effective date. [[source-adyen-docs-platforms-compliance-financial-products-account-statements]]

**UK merchant cash advances.** The September landing page’s financing and repayment language does not apply to UK advance communications. The December 27 marketing guide describes a sale of a portion of the user’s future sales receivables to Adyen. Avoid financing, funding and repayment terminology. In the interface show the advance amount, fee, total fulfillment amount, daily earnings deduction and estimated fulfillment period. [[source-adyen-docs-platforms-compliance-financial-products-marketing-user-communication]] [[source-adyen-docs-platforms-compliance-financial-products-user-interface]]

The December 27 Intelligent Money Movement guide makes enterprise accounts conditional on using Payouts or Enterprise issuing. Selecting fund management in the overview alone does not establish eligibility. [[source-adyen-docs-intelligent-money-movement-integration-overview]]

## Sources

- [[source-adyen-docs-intelligent-money-movement-integration-overview]] — 2026-12-27 · The December 27, 2026 Intelligent Money Movement integration guide maps enterprise payment acceptance, fund management, payouts and card issuing to integration choices, webhooks and reports.

- [[source-adyen-docs-intelligent-money-movement]] — 2026-09-15 enterprise Intelligent Money Movement overview for payment processing, merchant-to-balance-account funds flow, enterprise accounts, third-party payouts and issued-card spending; distinct from this concept's platform-user financial-product family, with no account-specific enablement or execution proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-keeping-records]] — 2024-modified, 2026-09-15-captured Marketplace financial-products service-record guide: five years after offering termination unless longer internal retention, with UK/Ireland vulnerable-customer record conditions; not legal advice or retention proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-foreign-exchange-fees]] — 2026-09-15 Marketplace financial-products FX rate/fee presentation guide with illustrative variable, fixed and intermediary-fee tables, including an inconsistent fixed-fee sample; not legal advice or a live quote.


- [[source-adyen-docs-payouts-payout-service-settle-funds]] — 2026-09-15 Payout Service guide for fee-net payable-batch internal settlement from merchant accounts to configured balance-platform accounts; example carries an unresolved SEK/EUR mismatch and does not establish beneficiary-bank receipt.


- [[source-adyen-docs-marketplaces-compliance-financial-products-eu-depositor-info-sheet]] — 2026-09-15 Marketplace-path Adyen N.V. EU depositor-information disclosure for Dutch scheme limits, aggregation, exceptions and dated reimbursement; separate UI guidance owns delivery/consent, and coverage of an individual account is not proven.


- [[source-adyen-docs-marketplaces-compliance-financial-products-pricing-and-eligibility]] — 2024-modified, 2026-09-15-captured Marketplace-path Adyen guideline for region- and product-qualified fee notices, pricing disclosures, fee conditions and eligibility review; not legal advice, current tariff or approval proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-french-intermediary]] — 2026-09-15 Marketplace-path France-qualified financial-products ORIAS intermediary-registration guideline for French-incorporated platforms serving French users, including director capacity, mandate, disclaimer and renewal; not legal advice or registration proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-customer-service-support]] — 2024-modified, 2026-09-15-captured Marketplace financial-products support guideline for two-line ownership, accessible/free channels, 24/7 critical-query intake and UK/Ireland vulnerable-customer measures; not legal advice or performance proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-reporting-to-adyen]] — 2026-12-27 · Adyen’s Marketplace financial-products guide covers event notifications and recurring reports to Adyen, including additional UK and Ireland complaint reporting.


- [[source-adyen-docs-marketplaces-compliance-financial-products-customer-complaints]] — 2024-modified, 2026-09-15-captured Marketplace financial-products complaints guideline on identification, retention, escalation and added UK/Ireland notices/timings; not legal advice or handling proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-user-interface]] — 2023-modified, 2026-09-15-captured Marketplace financial-products UI and disclosure/consent guideline with product/country conditions; expressly not legal advice or proof of implemented consent.


- [[source-adyen-docs-marketplaces-compliance-financial-products-account-statements]] — 2023-modified, 2026-09-15-captured Marketplace Business accounts/Issuing statement guideline for unchanged API data, Adyen template review, EU/US/UK product distinctions and prepaid on-demand-access exception; not legal advice or approval proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-marketing-user-communication]] — 2023-modified, 2026-09-15-captured Marketplace financial-products collateral review guide with dated Issuing, Business accounts and Capital country matrices; not legal advice or approval proof.


- [[source-adyen-docs-marketplaces-compliance-financial-products-vulnerable-users]] — 2026-09-15 UK/Ireland Marketplace-path financial-products staff guidance for recognizing, supporting and factually recording possible vulnerability; expressly not legal advice.


- [[source-adyen-docs-payouts-payout-service-getting-paid-on-demand-payouts]] — 2026-12-27 · Adyen’s 2026-12-27 Payout Service guide explains how to initiate on-demand bank payouts through Customer Area or POST /transfers and track them through Customer Area or webhooks.


- [[source-adyen-docs-payouts-payout-service]] — 2026-09-15 Payout Service landing page for payment-funded or externally funded standalone third-party bank/card disbursements and child guide routes; separate from legacy Online Payout API.


- [[source-adyen-docs-marketplaces-financial-products]] — 2023-modified, 2026-09-15-captured Marketplace financial-products hub for Business accounts, Capital, Issuing and Payouts; product-specific eligibility and activation remain in child guides.


- [[source-adyen-docs-marketplaces-compliance-financial-products]] — 2023-modified, 2026-09-15-captured Marketplace financial-products compliance-guideline hub mapping conditional review and product/region-scoped UI, statements, support, complaints, pricing, reporting, records and France topics; expressly not legal advice.


- [[source-adyen-docs-platforms-compliance-financial-products-keeping-records]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers financial product service record retention and examples of customer notices about merchant cash advances.


- [[source-adyen-docs-platforms-compliance-financial-products-customer-service-support]] — 2024-modified, 2026-09-15-captured Platforms financial-products support guideline for first/second-line ownership, accessible channels, 24/7 critical-query intake and UK/Ireland vulnerable-customer measures; not legal advice or service-performance proof.


- [[source-adyen-docs-platforms-compliance-financial-products-reporting-to-adyen]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms financial products guide covers event notifications and periodic reporting to Adyen, including additional UK and Ireland requirements.


- [[source-adyen-docs-platforms-compliance-financial-products-customer-complaints]] — 2024-modified, 2026-09-15-captured Platforms financial-products compliance-guideline page on complaint identification, handling, recordkeeping, escalation and extra UK/Ireland steps; expressly not legal advice or current compliance certification.


- [[source-adyen-docs-platforms-compliance-financial-products-marketing-user-communication]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms collateral review guide covers financial-product communications, including distinct UK Capital guidance for business loans and merchant cash advances.


- [[source-adyen-docs-platforms-compliance-financial-products-account-statements]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers business account and Issuing statement requirements in the EU, US and UK, including revised UK branch names.


- [[source-adyen-docs-platforms-financial-products]] — 2023-modified, 2026-09-15-captured Platforms financial-products hub for Business accounts, Capital, Issuing and Payouts; product-specific eligibility and activation remain in child guides.


- [[source-adyen-docs-financial-products]] — 2026-09-15 captured Adyen Financial Products landing page for Business accounts, Capital, Issuing and Payouts descriptions and child navigation.

- [[source-adyen-docs-platforms-compliance-financial-products-user-interface]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms interface guide covers financial product disclosures and consent, including US non-hosted onboarding and UK Capital merchant cash advances.

- [[source-adyen-docs-platforms-compliance-financial-products-eu-depositor-info-sheet]] — 2026-09-15 Adyen N.V. EU depositor-information disclosure on Dutch scheme limits, aggregation, exceptions and dated reimbursement periods; separate UI guide owns EU Business accounts delivery/consent.


- [[source-adyen-docs-platforms-compliance-financial-products]] — 2023-modified, 2026-09-15-captured Platforms financial-products compliance-guideline hub mapping product-scoped UI, statements, support, complaints, pricing, reporting, records and France topics; not legal advice or approval proof.


- [[source-adyen-docs-platforms-compliance-financial-products-pricing-and-eligibility]] — 2024-modified, 2026-09-15-captured Platforms financial-products pricing/fee-change and eligibility guideline, with distinct EU/US/UK notice, product fee and Adyen-review conditions; not a current tariff or offer.

- [[source-adyen-docs-platforms-compliance-financial-products-foreign-exchange-fees]] — 2026-09-15 Platforms financial-products FX rate/fee disclosure guideline with illustrative variable, fixed and third-party-fee tables; not legal advice or a live quote.



- [[source-adyen-docs-platforms-compliance-financial-products-french-intermediary]] — 2026-09-15 France-qualified Platforms financial-products ORIAS intermediary-registration guide for French-registered platforms serving French users, including director capacity, Adyen mandate, disclaimer and renewal; not legal advice or registration proof.



- [[source-adyen-docs-platforms-compliance-financial-products-vulnerable-users]] — 2026-09-15 UK/Ireland Platforms financial-products staff guidance for recognizing, supporting, and factually recording vulnerable-user circumstances; expressly not legal advice.


## Related

- [[adyen]] — provider context.

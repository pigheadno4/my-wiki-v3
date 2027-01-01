---
title: "Adyen Risk Management"
type: concept
category: technology
tags: [adyen, risk-management, protect, fraud, disputes]
---

## Overview

Protect is Adyen's risk-management engine. Adyen's captured overview says payment risk evaluations can result in a block, allow, or review action, based on account risk settings, a risk profile, and rules on that profile.

## Configuration and scope

The 2026-09-15 documentation snapshot describes Protect as enabled by default, with a default risk profile available when risk management is first configured. Company risk settings and at least one risk profile are needed in either the basic or premium tier. Premium features are enabled in risk settings and extend the basic feature set with machine-learning fraud detection, custom rules and backtesting, experiments, and case management. Adyen recommends high-quality payment-request data and review of its recommended and required integration options; the overview does not itself establish that every example field is mandatory or guarantee a fraud or authorization result.

The risk-management documentation also routes to dispute monitoring and handling through Customer Area or the Disputes API. This page is a documentation snapshot, not proof of a merchant account's premium enablement or a particular payment or dispute outcome.



## Point-of-sale risk-rule boundary

The Adyen POS guide fetched 2026-09-15, whose raw metadata says last modified 2022-12-26 and calls the engine RevenueProtect, describes a separate Customer Area switch for POS risk checks. It focuses on MOTO and Manual Key Entry (MKE), not routine in-person payments. At company scope the switch defaults across merchant accounts; a merchant account can override company settings. The guide says the company default profile applies once enabled and recommends a dedicated profile when that merchant account processes only POS, because ecommerce-oriented shared-IP and shopper-reference rules can wrongly decline terminal traffic. It also describes MOTO/MKE as having no liability shift and merchant fraud-chargeback liability. These dated POS claims do not establish current Protect account settings or the liability of other POS entry modes. [[source-adyen-docs-point-of-sale-risk-management-pos]]
## December 2026 documentation changes

> [!warning] Contradiction
> The December 27 dispute timeframes guide gives 21 days to answer a Klarna request for information for consumer reason codes. September’s table gave 14 days. Check the reason code before using that window. `unauthorized_purchase` has a seven-day window and `high_risk_order` has a 96-hour window. [[source-adyen-docs-risk-management-understanding-disputes-dispute-timeframes]]

## December 27, 2026 guide revisions

The December 27 peak-season guide directs merchants seeing an unexpected rise in Protect blocks to investigate affected transactions and rules in **Blocked by risk** before changing settings. The separate September advice about more lenient RevenueProtect rules does not carry over to Protect. Its omission alone cannot establish retirement of RevenueProtect. [[source-adyen-docs-industries-peak-season-risk-and-disputes]]

> [!info] Documentation changes
> **ACH Direct Debit.** For business payments, ask the business customer to allow ACH Company ID `8263863381` at their bank to avoid R29. December 27 adds a separate instruction for merchants using Adyen top-ups to allow `2638633811` at their own bank. Do not interchange these IDs. The new outdated routing number error `1063_201` is distinct from the blocked account error `1063_101`. AdyenACH does not automatically replace outdated routing numbers. Ask the shopper for a FedACH-verified replacement. [[source-adyen-docs-payment-methods-ach-direct-debit]]

> [!warning] Contradiction
> The earlier wiki treated November 1 as a universal switch to direct Klarna requests for information (RFIs). September 15 announced the change. The December 27 guide says both routes remain supported during transition. Disputes opened around November 2026 or earlier can still begin with Dispute Notification. An unresolved complaint can then escalate. Once Klarna requests information the merchant must respond. [[source-adyen-docs-risk-management-chargeback-guidelines-klarna-chargebacks]]
>
> For `return`, `goods_not_received`, `faulty_goods`, `already_paid` and `incorrect_invoice`, the reason-code table changed from 14 days after RFI receipt on September 15 to 21 days on December 27. Both tables give seven days for `unauthorized_purchase` and 96 hours for `high_risk_order`. Check the individual case deadline. [[source-adyen-docs-risk-management-understanding-disputes-dispute-reason-codes]] [[source-adyen-docs-risk-management-chargeback-guidelines-klarna-chargebacks]]
>
> For PayPal marketplace disputes, the October wiki overstated the availability of a full inquiry refund. Both captures list that action but instruct readers to avoid refunding an open dispute and follow the dispute process through resolution. An API reason code does not authorize submitting defense documents before Notification of Chargeback. [[source-adyen-docs-risk-management-chargeback-guidelines-paypal-chargebacks]]

Both captures describe auto-defense as typically limited to credit or debit card disputes. They exclude alternative payment methods and disputes requiring defense at the RFI stage. Customer Area access does not establish eligibility. December’s example covers refunds made before the chargeback was sent that together exceed 90% of the captured amount. A single full or partial refund can qualify, as can multiple partial refunds. Exactly 90% falls outside the example. Adyen does not guarantee auto-defense. [[source-adyen-docs-risk-management-manage-disputes]]

The October wiki overstated the order of scheme arbitration events. On both dates merchants who handle pre-arbitration themselves can receive `SCHEME_ARBITRATION` before deciding or after declining. December separately describes enabling `disputeCategory` on Standard webhooks, excluding `NOTIFICATION_OF_FRAUD` and `NOTIFICATION_OF_CHARGEBACK`. [[source-adyen-docs-risk-management-disputes-api-dispute-notifications]]

The wiki found inconsistent routes in the September 15 guide. General dashboard instructions used **Analytics → Risk & dispute analytics**, while Refund activity directed users to **Insights → Risk & dispute management**. On December 27 both sections use **Analytics → Risk & dispute analytics**. Neither capture establishes whether both routes worked. [[source-adyen-docs-risk-management-dispute-and-fraud-monitoring]]

## Sources

- [[source-adyen-api-explorer-webhooks-latest-post-prearbitration-declined]] — 2026-09-15-captured PREARBITRATION_DECLINED webhook reference; the page gives a declined-case event without case-ID or subsequent outcome detail.


- [[source-adyen-api-explorer-disputes-latest-post-supplydefensedocument]] — 2026-09-15 Disputes Service v30 test reference for dispute-scoped defense-document supply, required document fields and request-level `success`; upload is separate from final defense and dispute outcome.


- [[source-adyen-api-explorer-disputes-latest-post-retrieveapplicabledefensereasons]] — captured Disputes API v30 TEST reference for retrieving applicable defense reasons and document requirements for a specific dispute; lookup and material sufficiency are separate from defense outcome (API Explorer snapshot, 2026-09-15).


- [[source-adyen-api-explorer-disputes-latest-post-deletedisputedefensedocument]] — 2026-09-15-captured Disputes API TEST v30 `POST /deleteDisputeDefenseDocument` reference for deleting a previously supplied defense document; response success is distinct from dispute outcome.


- [[source-adyen-api-explorer-disputes-latest-post-defenddispute]] — 2026-09-15 Disputes API v30 POST /defendDispute reference for selected reason, dispute PSP reference and merchant account code; response success concerns the request, not the dispute outcome.


- [[source-adyen-api-explorer-disputes-latest-post-acceptdispute]] — 2026-09-15-captured Disputes API v30 test-server reference for accepting a dispute by dispute PSP reference and merchant account, with request-level success response and separate final-status guidance.


- [[source-adyen-api-explorer-disputes-latest-overview]] — 2026-09-15-captured Disputes API v30 overview for API-key/live-credential requirements and five accept, defend, reason and document routes; endpoint schemas and case outcomes belong to child references.


- [[source-adyen-docs-risk-management-understanding-disputes-dispute-reason-codes]] — 2026-12-27 · Adyen’s December 27, 2026 webpage guide explains dispute categories and scheme-specific reason codes for chargebacks, requests for information and nondefendable fraud notifications, with applicable response windows and evidence requirements.


- [[source-adyen-docs-payment-methods-ach-direct-debit]] — 2026-12-27 · Adyen’s December 27, 2026 ACH Direct Debit overview covers online payment eligibility, bank authorization and recovery from failed debits.


- [[source-adyen-docs-industries-peak-season-risk-and-disputes]] — 2026-12-27 · The 2026-12-27 Adyen guide covers peak-season Protect risk monitoring and dispute readiness within the Adyen Uplift context.


- [[source-adyen-docs-development-resources-migrating-payment-data-import-data-into-referral-lists]] — 2020-modified bulk referral CSV import guide for encrypted Support upload, sensitive type-specific fields and trust/block/delete flags; import acceptance and effective risk scope remain separate (2026-09-15 snapshot).


- [[source-adyen-docs-point-of-sale-mail-and-telephone-order-moto-avs-responses-pos]] — 2026-09-15 Adyen POS MOTO AVS code mapping for issuer address comparisons, Unknown/partial results, named card/region support and Android/legacy-terminal exclusion


- [[source-adyen-docs-point-of-sale-risk-management-pos]] — 2026-09-15 capture of Adyen's dated POS RevenueProtect guide for MOTO/MKE risk rules, account scope, profile tuning, liability warning, and Terminal API refusal test.


- [[source-adyen-docs-risk-management-chargeback-guidelines-cartes-bancaires-chargebacks]] — Adyen Cartes Bancaires chargeback page for non-defendable reason code 45 and three limited automatic-defense grounds (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-cash-app-pay-chargebacks]] — Adyen Cash App Pay dispute guide (webpage snapshot, 2026-09-15) for initiation timing, NoC-based defense, liable-account debit, and final accepted-defense reversal.


- [[source-adyen-docs-risk-management-chargeback-guidelines-nyce-chargebacks]] — NYCE NoC-based 30-day defense deadline, provisional reversal, and conditional second-chargeback rules.


- [[source-adyen-docs-risk-management-skip-risk-rules]] — per-transaction, case-sensitive payment-request parameter for skipping risk rules while retaining processing and ShopperDNA attributes (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-eftpos-chargebacks]] — Adyen eftpos guide to mandatory responses to the first RFI and, if issued, the second RFI, issuer review windows, and an undefendable final chargeback (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-billdesk-chargebacks]] — Adyen India domestic BillDesk dispute guide for supported card/UPI management, NoC defense, the qualified 60-day outcome, first-chargeback finality, and issuer pre-arbitration (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-uploader]] — Adyen guide to CSV import of external-acquirer chargebacks for Protect, with company placement, 1,000-payment CSV limit, irreversible status update, and external dispute ownership (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-twint-chargebacks]] — 2026-09-15 TWINT dispute guide for 100-day initiation anchors, 10-calendar-day defense, conditional 45-day won path, journals/webhooks, debit outcomes, and its dated no-fee statement.


- [[source-adyen-docs-risk-management-chargeback-guidelines-sepa-chargebacks]] — Adyen SEPA Direct Debit chargeback guide (webpage snapshot, 2026-09-15) for shopper initiation windows, non-defensibility, refund overlap, CHARGEBACK notification, and precautions.


- [[source-adyen-docs-risk-management-control-traffic]] — Adyen control-traffic guide for random risk-evaluation sampling, selection exclusions, premium-rule boundaries, and live Customer Area inspection (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-configure-your-risk-profile-risk-field-reference]] — Protect risk-data quality and example request-field map, distinguishing optional recommended fields from configured-rule needs and the Checkout API delivery-date version split (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-mexicodomestic-chargebacks]] — Adyen Mexico domestic chargeback guide (webpage snapshot, 2026-09-15) for optional RFI, NoC-based defense, second chargeback, and optional arbitration pursuit.


- [[source-adyen-docs-risk-management-chargeback-guidelines-jcb-chargebacks]] — Adyen JCB dispute guide for optional RFI, first defense, conditional reversal, second chargeback, and arbitration timing (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-unionpay-chargebacks]] — UnionPay-specific chargeback guide with dated eligibility, optional RFI, NoC defense, pre-arbitration, and finality conditions (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-american-express-chargebacks]] — 2026-09-15 American Express dispute-stage guide for optional RFI, RFI and NoC defense windows, document finality, debit and reversal events, and exceptional second chargeback; no fee amount stated.


- [[source-adyen-docs-risk-management-configure-your-risk-profile-post-auth-rules]] — built-in post-authorization AVS, CVC, and liability-shift risk-rule guide, with default-disabled state, Block/Allow paths, recurring limits, and decline warning (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-shopper-dna]] — premium, role-gated Shopper DNA transaction-network visualization and phased strong-identifier rollout, with PII masking qualifications (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-run-ab-test-experiments]] — Adyen Protect guide for premium risk-profile A/B experiments on live merchant-account traffic, including split, stop, exclusion, and reporting limits (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-diners-discover-chargebacks]] — Adyen Diners/Discover dispute guide (webpage snapshot, 2026-09-15) for optional RFI, chargeback defense, conditional reversal, pre-arbitration, and arbitration filing.


- [[source-adyen-docs-risk-management-chargeback-guidelines-mastercard-chargebacks]] — Adyen Mastercard chargeback guide with defense timing, reason-code arbitration exceptions, conditional pre-arbitration, and finality and fee limits (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-automate-submitting-referrals]] — 2026-09-15 Adyen Referrals API guide for company-account block/trust list scope, actions and setup, input limits, skip/failure behavior, and test-endpoint payload examples.


- [[source-adyen-docs-risk-management-chargeback-guidelines-afterpay-chargebacks]] — region-qualified Afterpay/Cash App Afterpay/Clearpay dispute guide for the dated NoC transition, 13-day defense and 30-day decision windows, final routes, conditional fraud liability, and fees (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-elo-chargebacks]] — Adyen Elo chargeback guide with optional RFI, merchant defense, Adyen-handled pre-arbitration, and Elo arbitration terms (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-understanding-disputes-dispute-timeframes]] — 2026-12-27 · Adyen’s 2026-12-27 dispute timeframes guide gives merchants 21 calendar days from the Klarna RFI date for consumer reason codes and allows responses only at the RFI stage.


- [[source-adyen-docs-risk-management-chargeback-guidelines-accel-star-chargebacks]] — Adyen Accel/STAR fraud and non-fraud chargeback guide with reason-dependent windows, NoC-based defense timing, and distinct reversal/finality paths (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-pulse-chargebacks]] — Adyen PULSE chargeback guide (webpage snapshot, 2026-09-15) covering the default and fraud reason code 4868 flows, defense timing, qualified reversals, and route-specific finality.


- [[source-adyen-docs-risk-management-automate-submitting-referrals-referrals-api-reference]] — test-platform Referrals API schema for company-scoped block/trust/delete uploads, conditional address and PSP-reference payloads, and rate limits (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-riverty-chargebacks]] — Riverty-specific dispute guide for the 14-day first RFI, optional five-day second-RFI appeal, fraud-notice cutoff, final chargeback and conditional fees (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-configure-your-risk-profile-machine-learning-rules]] — Adyen Protect guide to basic/premium bot and fraud machine-learning rules, pre-authorization thresholds, Allow-rule effect, and signal inspection (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-manage-disputes]] — 2026-12-27 · Adyen’s December 27, 2026 Customer Area guide covers merchant chargeback handling, conditional Adyen auto-defense and eligible merchants’ responses to issuer-initiated pre-arbitration with Adyen approval.


- [[source-adyen-docs-risk-management-configure-your-risk-profile-risk-lists]] — Adyen risk-lists guide for default and premium custom lists, company or merchant scope, supported payment-method settings, and editing routes (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-configure-your-risk-profile-custom-rules]] — Protect premium custom-rule guide for pre/post-authorization actions, condition building, qualified Dynamic 3DS triggers, pre-authorization backtesting, and profile copy (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-klarna-chargebacks]] — 2026-12-27 · Adyen’s December 27, 2026 Klarna chargeback guide covers merchant responses to Klarna disputes through the Disputes API or Customer Area during the transition to direct RFI handling.


- [[source-adyen-docs-risk-management-fraud-data-collection]] — Adyen Web fraud-data collection guide (webpage snapshot, 2026-09-15) distinguishing automatic checkout collection from API-only SDK handoff, Protect-independent defaults, privacy duties, and collected-data categories.


- [[source-adyen-docs-risk-management-chargeback-guidelines]] — Adyen chargeback-guidelines directory linking to scheme- and payment-method-specific guides (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-understanding-disputes]] — Adyen dispute-definition and navigation page for issuer-raised chargebacks, method-dependent disputability, optional notices, and linked defense/timeframe guidance (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-configure-your-risk-profile]] — Protect risk-profile configuration guide covering basic/premium rule availability, rule timing and priority, and result/analytics routes (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-create-a-risk-profile]] — Adyen Protect guide to creating company-account risk profiles, assigning merchant defaults, and overriding a payment by profile reference (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-configure-risk-settings]] — Adyen Customer Area risk-settings guide (webpage snapshot, 2026-09-15) for company and merchant overrides, basic/premium controls, company-wide Protect disablement, and live-only region migration.


- [[source-adyen-docs-risk-management-handle-risk-rule-notifications]] — Adyen online-payment risk results in API responses and Standard webhooks, including optional formatting and Protect premium limits (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-chargeback-guidelines-visa-chargebacks]] — 2026-09-15 Adyen Visa dispute guide distinguishing Allocation, Collaboration, and RDR, with dated defense windows, fund-return timing, pre-arbitration, and arbitration exposure.


- [[source-adyen-docs-risk-management-chargeback-guidelines-paypal-chargebacks]] — 2026-12-27 · Adyen’s December 27, 2026 guide explains how marketplaces handle PayPal inquiries and defend claims for sellers through the Disputes API or Customer Area.


- [[source-adyen-docs-risk-management-case-management]] — premium manual-review cases after authorization, with capture-delay, configurable decision effects, role, and irreversible-cancellation qualifications (webpage snapshot, 2026-09-15)


- [[source-adyen-docs-risk-management-avs-checks]] — 2026-09-15 Adyen AVS guide for billing-address checks, post-authorization rules, card/issuer limits, and simulated test versus live response mapping.


- [[source-adyen-docs-risk-management-disputes-api]] — Adyen Defend Disputes API workflow for webhook-triggered retrieval, evidence upload, final defense submission, and approval-qualified pre-arbitration (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-understanding-disputes-dispute-process-and-flow]] — Adyen dispute-stage and monitoring guide, including chargeback debit, defense, conditional pre-arbitration, and `CHARGEBACK_REVERSED` status and finality qualifications (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management-disputes-api-dispute-notifications]] — 2026-12-27 · Adyen’s December 27, 2026 Standard webhook guide covers merchant setup and interpretation of dispute events, including optional dispute categories and payment references.


- [[source-adyen-docs-risk-management-chargeback-guidelines-ach-chargebacks]] — 2026-09-15 Adyen webpage guide to non-defensible ACH Direct Debit returns, return-stage webhooks, refund overlap, reason-code retry limits, and test fixtures.


- [[source-adyen-docs-risk-management-dispute-and-fraud-monitoring]] — 2026-12-27 · Adyen’s December 27, 2026 Customer Area Risk & dispute analytics guide covers the Allowed by risk and Blocked by risk tabs, dispute and refund analysis, and company-account Visa and Mastercard monitoring.


- [[source-adyen-docs-risk-management-disputes-api-disputes-api-reference]] — Adyen Defend Disputes API reference for request errors and scheme-specific defense reason and document type codes (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-risk-management]] — Adyen risk-management overview (webpage snapshot, 2026-09-15) for Protect's risk-decision framing, tiered features, configuration prerequisites, data-quality recommendation, and dispute routes.

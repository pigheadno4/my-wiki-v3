---
title: "Adyen for Platforms"
type: concept
category: technology
tags: [adyen, platforms, onboarding, split-payments, payouts]
---

## Definition

> [!warning] Contradiction
> **CashOut minimum.** The overview lists 0.01 (December 27, line 65). The request guide gives a minimum of 1 for EUR, USD, GBP and AUD (September 15, line 306 and December 27, line 934). The enforced minimum is unresolved. [[source-adyen-docs-marketplaces-cash-out-instantly]] [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-request]]

Adyen for Platforms is Adyen's current platform-integration overview for commerce, ordering/POS, retail-management and SaaS businesses that process online and/or in-person payments on behalf of their users. The 2026-09-15 snapshot routes to user onboarding and Adyen verification, split payment processing, managed/custom payouts, risk, and reports. It points to a separate marketplace integration guide when that model fits better. [[source-adyen-docs-platforms]]

## Evidence boundary

The separate [[source-adyen-docs-marketplaces|Marketplaces guide]] is a route within Adyen for Platforms for a branded marketplace that processes online payments only; its buyers recognize the marketplace brand, while the platform processes on behalf of its users and can split funds before payout. This guide does not identify legal seller, merchant of record or fund ownership for a specific payment. Its dated regional footnote about in-person payments does not override the marketplace online-only criterion. Keep this modern route separate from [[adyen-classic-platforms|Classic Platforms]].


The landing page does not define the detailed legal-entity/account-holder/balance/liable/reserve/transfer-instrument model, API roles, verification capabilities or status transitions. A platform and its users are distinct actors, but “on behalf of” does not identify a merchant of record, legal seller, payee or fund owner for a particular transaction. Country and acquiring-region lists are dated and distinct; the Channel Islands and Isle of Man are excluded for in-person payments and store creation. Issuing and business accounts have their own availability and verification conditions. The December verification guide describes Capital as invite-only with no additional verification checks. That statement does not waive grant requirements. Acceptance and verification requirements both apply to allowing `receiveGrants`. December requires acceptance for each grant after configuration and before payout. Payout requires approval as well as acceptance. See [[source-adyen-docs-platforms-verification-requirements]] and [[adyen-capital]]. The page is not proof of onboarding approval, payment authorization, split execution, payout or bank receipt.

> [!warning] Onboarding scope changed between the September and December guides
> For unincorporated partnerships from onboarding v3, September specified the Legal Entity Management API only. December also lists hosted onboarding, still limited to selected countries or regions. [[source-adyen-docs-platforms-onboard-users-onboarding-versions-onboarding-v4]]
>
> September grouped the US Customer Identification Program disclosure with business accounts. December groups it with all financial products for US users. For custom, non-hosted onboarding, platforms must present the disclosure before collecting personal information and show it first if it shares a screen with the fields. [[source-adyen-docs-platforms-verification-requirements]]

**Payment methods.** December lists BLIK for ecommerce and POS, where September listed ecommerce only. It distinguishes `mbway` for ecommerce from `mbway_pos` for POS. December explicitly excludes adding `mbway_pos` through the Management API. Retrieve it through that API once it is active in Customer Area. Only for methods that can be requested through the API, December specifies sending the scheme or wallet type in `type`. September’s table called this a variant despite the `visa` example. Confirm support separately from enablement. [[source-adyen-docs-platforms-payment-methods]] [[source-adyen-docs-platforms-payment-methods-api]]

**On-demand top-ups.** December adds Canada to the verified bank account route with `eft_directdebit_CA` in CAD. For this route the guide requires both `receiveFromPlatformPayments` and `receiveFromTransferInstrument` to be allowed. December’s omission of the September verification status wording does not establish a waiver. [[source-adyen-docs-platforms-top-up-balance-account-on-demand-top-ups]]

**Online payment splits.** The October 16 wiki summary reflected September’s missing-instructions rule but also incorrectly required payment and webhook records together for every outcome. Both guides require webhook setup without making that pair a universal test for completion. In December, request instructions take precedence over matching store profile rules. When neither supplies applicable instructions, Adyen evaluates transaction-specific fallback rules. If no fallback applies, it books the full amount and fees to the liable account. The overview does not specify every fallback’s destination. Separately, without valid `receiveFromPlatformPayments` for the account holder, Adyen books the full amount to the platform’s liable account. [[source-adyen-docs-platforms-online-payments]]

The October 18 summary overstated the array requirement. Use `splits` for explicit authorization, capture or refund instructions. Capture splitting requires a method supporting separate captures. For potential chargebacks use `platformChargebackLogic` at authorization or capture, or balance-platform default chargeback logic. The narrower December split guide omits the whole-transaction default. Its silence cannot establish a processing change. [[source-adyen-docs-platforms-online-payments]] [[source-adyen-docs-platforms-online-payments-split-transactions]]

**Scheduled top-ups.** December adds verified bank accounts in Canada via EFT direct debit to September’s EU, UK and US list. Check enablement, credentials, webhook subscriptions and the user’s capability separately. The October 18, 2026 wiki summary conflated evaluating a sweep with meeting its condition. In the example, when the available balance drops below EUR 5,000, Adyen initiates an incoming EUR 1,000 request from the user’s verified transfer instrument. The transfer can fail. [[source-adyen-docs-platforms-top-up-balance-account-scheduled-top-ups]]

## December 2026 documentation changes

> [!warning] Contradiction
> In the December 27 Balance Platform API Explorer responses, `userSettlementTimeZone` is optional in each managed payout schedule returned by the list and individual retrieval operations. The November 2 tables marked it required. `userSettlementTime` remains required. These are response fields in the two GET operations. [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-balanceplatformid-payoutschedules]] · [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-balanceplatformid-payoutschedules-id]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Multi pay-in refunds.** Before initiating a refund with Adyen, have a customer repayment process in place in the pay-in partner’s system. Adyen returns the funds to the multi pay-in account. The partner is responsible for repaying the customer. Adyen strongly recommends explicit splits for partial refunds. [[source-adyen-docs-marketplaces-multi-pay-in-payments]] [[source-adyen-docs-marketplaces-multi-pay-in-refunds]]
>
> **Requests without splits.** For a refund equal to the original payment amount, September 15 instructed that Adyen debit the accounts in the authorization split ratio, excluding capture instructions. If the authorization had no splits, Adyen debited the whole refund from the marketplace’s liable balance account. That logic can still apply outside the December pilot. [[source-adyen-docs-marketplaces-multi-pay-in-refunds]]
>
> **December 27 pilot.** For refund requests without split instructions, Adyen first applies any applicable default refund logic configured for the balance platform. In its absence, Adyen uses the capture ratio only when refunding one full capture in full, including an overcapture. Otherwise Adyen debits the whole refund from the marketplace’s liable balance account, including for refunds of partial captures. Verify pilot enrollment. This guidance establishes no new support for separate authorization and capture. [[source-adyen-docs-marketplaces-multi-pay-in-refunds]]
>
> **Payout examples.** For a future-dated on-demand payout through the Transfers API, supply `executionDate.date` within 30 days in `POST /transfers` even where SDK examples omit the date. The Customer Area procedure asks for a transfer date without specifying this API limit. For scheduled payouts, the December Wednesday example sends USD and shows EUR in the response. This discrepancy does not establish currency conversion. [[source-adyen-docs-marketplaces-custom-payouts-on-demand-payouts]] [[source-adyen-docs-marketplaces-custom-payouts-scheduled-payouts]]

> [!warning] Contradiction
> **Changing a balance account with an active managed payout schedule.** The September testing instructions required deletion of the active schedule before changing the balance account time zone. December permits changes to the balance account’s `timeZone` or `salesDayClosingTime` that keep the closing time within the schedule maximum. If the change would exceed that maximum, first delete the schedule applied to that balance account. This does not require deleting a platform-level schedule. Deactivating it is insufficient. [[source-adyen-docs-platforms-managed-payouts-use-managed-payouts]]

> [!warning] Contradiction
> **Multi pay-in without refund splits.** The December 27 Platforms guide includes a step before the balance platform default described above for Marketplaces. In the Platforms refund split logic pilot, Adyen first checks for applicable split instructions in the store’s split configuration profile, then for default refund logic on the balance platform. Only if neither applies does Adyen use the full-capture ratio rule above, with the liable account covering the entire refund in the other cases. The September authorization rule can still apply outside the pilot. Check the guide for the specific integration. [[source-adyen-docs-platforms-multi-pay-in-refunds]]

For scheduled custom payouts, every priority supplied at configuration must yield a valid route. At execution Adyen uses the first priority in the configured order that yields a valid route for the transfer amount. Both dated guides offer Customer Area or webhook tracking. The webhook route requires acknowledgement. [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts]]

> [!warning] Contradiction
> The wiki found a change in the result lists for managed payout schedule and custom sweep execution GETs. November 2 included `skipped` alongside `succeeded` and `failed` in filters and results. December 27 lists only the latter two. The sweep success and failure webhook references likewise omit `skipped` from optional `data.result` after listing it on November 7. This does not establish runtime removal, rejection of older filters or retirement of a separate event. [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-payoutschedules-id-executions]] [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-sweeps-sweepid-executions]] [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-succeeded]] [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-failed]]
>
> The November wiki overstated the sweep webhook ID. Both versions of the success and failure references call `data.id` the resource ID without specifying an execution ID. Consult each event’s own payload. The sweep GET documents an optional transfer ID but gives no return-monitoring procedure. December’s Configuration API directory adds that GET even though its individual November reference already existed. [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-succeeded]] [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-failed]] [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-sweeps-sweepid-executions]] [[source-adyen-api-explorer-balanceplatform-latest-overview]]

**Other operations.** The September 15 overview distinguished live keys for Adyen for Platforms in Customer Area and Issuing in Balance Platform Customer Area. The earlier wiki obscured this distinction. The December overview links to test and live Customer Areas without detailing those product paths. It does not establish credential migration. [[source-adyen-api-explorer-balanceplatform-latest-overview]]

For the balance account’s transaction rules, November 2 allowed `enforceSCA` only for authentication. December 27 also allows authorization. For a matching rule with this outcome the 3D Secure prompt and decline on failure or timeout remain. [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transactionrules]]

> [!warning] Contradiction
> The October wiki treated the legal entity creation reference’s four described types as a closed list. Both September 15 and December 27 omit `unincorporatedPartnership` from that description yet document its conditional object and use it in examples. Neither establishes runtime acceptance or an enforced closed list. [[source-adyen-api-explorer-legalentity-latest-post-legalentities]]

December 27 marks `balancePlatform.managedRisk.balance.block.released` deprecated and directs subscribers to Balance Webhooks v1 `balancePlatform.balanceAccount.balance.block.released`. September 15 had no deprecation notice. Neither date establishes retirement. [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-balance-block-released]]

> [!warning] Contradiction
> **Transfers v4.** The October 30 wiki obscured September’s separate live key instructions for Adyen for Platforms and Issuing. The December 27 overview links to test and live Customer Areas without establishing an Issuing credential migration. The wiki finds a December bank transfer example returning HTTP 202 with status `refused` and reason `notEnoughBalance`, beyond the documented refusal descriptions. The GET list examples on both dates span more than the stated six-month limit. They do not establish an exception. [[source-adyen-api-explorer-transfers-latest-overview]] [[source-adyen-api-explorer-transfers-latest-post-transfers]] [[source-adyen-api-explorer-transfers-latest-get-transfers]]
>
> **Transfer notifications.** Check the direction of the transfer before interpreting `booked`. The October 31, 2026 transfer-created summary generalized a deduction example. The transfer-updated summary explicitly introduced status examples and limited its deduction conclusion to bank payouts. Both September 15 and December 27 update captures illustrate a debit for an outgoing bank payout and a credit for an incoming ordinary internal transfer. Booking alone does not establish beneficiary-bank receipt. The wiki flags conflicts between beneficiary reference rules and examples in both webhook references, and between outer and nested statuses in the cancelled and failed bank direct-debit update examples. [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-created]] [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-updated]]
>
> **Country-specific verification.** The wiki finds inconsistent instructions in the December 27 onboarding guides.
>
> - France and Germany list dated direct deposit forms with a bank stamp or signature. For an unsupported document error both advise against those forms and recommend a bank statement or voided check. [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-france]] [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-germany]]
> - The UK guide lists a company number or UTR for organizations, but the organization row in its format table marks only VAT. The separate VAT or absence-reason requirement does not establish that VAT alone suffices for registration. [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-united-kingdom]]
> - The US guide exempts online banking screenshots and voided checks or deposit slips from its date rule. General upload and rejection lists do not restate the exceptions. Acceptance of an undated upload remains unresolved. [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-united-states]]

The Australian and Canadian guides describe a usual 24–48-hour manual review period. This is an estimate without a guarantee of approval. [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-australia]] [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-canada]]

## Sources

- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-australia]] — 2026-12-27 · Adyen for Platforms’ Australian onboarding guide covers organization, individual and payout bank account verification and how to resolve failed checks.
- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-canada]] — 2026-12-27 · Adyen for Platforms’ Canadian onboarding guide covers organization, individual and payout bank account verification and how to resolve failed checks.
- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-france]] — 2026-12-27 · This Adyen for Platforms guide covers organization, individual and payout bank account verification when onboarding users in France.
- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-germany]] — 2026-12-27 · Adyen for Platforms’ Germany onboarding guide covers business, individual and payout bank account verification and how to resolve failed checks.
- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-united-kingdom]] — 2026-12-27 · Adyen for Platforms’ UK onboarding guide covers verification of organizations, individuals and users’ payout bank accounts.
- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines-united-states]] — 2026-12-27 · This Adyen for Platforms guide covers US onboarding checks and remedies for failed organization, individual and payout bank account verification.

- [[source-adyen-docs-platforms-kyc-verification-codes-sub-errors]] — 2026-12-27 · Adyen for Platforms and Adyen Issuing KYC suberror reference for identifying verification causes and applicable remediating action codes.

- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-failed]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform Webhooks latest reference describes POST balancePlatform.balanceAccountSweepExecution.failed, which Adyen sends when a balance-account sweep execution fails.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweepexecution-succeeded]] — 2026-12-27 · The 2026-12-27 Balance Platform webhooks latest reference documents POST balancePlatform.balanceAccountSweepExecution.succeeded, the notification Adyen sends to a webhook receiver when a sweep execution succeeds.


- [[source-adyen-api-explorer-transfers-latest-get-transactions-id]] — 2026-11-07-captured Transfers API v4 TEST transaction-by-ID read for balance-account pending/booked state, amount, dates and related identifiers; booking does not prove external bank receipt.


- [[source-adyen-api-explorer-transfers-latest-get-transfers-id]] — 2026-11-07 Transfers API v4 TEST detail read by transfer ID, with status and optional event/accounting/review data; booking is distinct from bank receipt.


- [[source-adyen-api-explorer-transfers-latest-post-transfers-transferid-returns]] — 2026-11-07-captured Transfers API v4 TEST return initiation by original transfer ID, with optional Authorised/Declined status readback; this does not prove a booked return or bank receipt.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-onboardinglinks]] — 2026-11-03-captured Legal Entity Management API v4 TEST reference for a one-use, four-minute hosted-onboarding URL tied to a legal-entity ID; link issuance is not onboarding or verification approval.


- [[source-adyen-api-explorer-legalentity-latest-get-themes-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST theme-detail GET for hosted-onboarding link appearance; returned configuration does not establish onboarding or payment outcome.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-checktaxelectronicdeliveryconsent]] — 2026-11-03-captured Legal Entity Management API v4 TEST status lookup for a legal entity's electronic-delivery consent for US1099-K; optional boolean readback does not establish tax-form delivery or compliance.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-pciquestionnaires-pciid]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET for a signed PCI questionnaire by signer legal-entity ID and questionnaire ID; optional readback fields do not independently establish current validity, PCI compliance or capability approval.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-pciquestionnaires-signingrequired]] — 2026-11-03-captured LEM v4 TEST calculation of whether a legal entity's user must sign PCI questionnaires, with optional sales-channel input; the returned flag is not signing or PCI compliance proof.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-pciquestionnaires]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET for a legal entity's signed PCI questionnaire IDs and creation/expiration metadata; readback does not establish current PCI compliance or card-processing capability.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-pciquestionnaires-signpcitemplates]] — 2026-11-03-captured Legal Entity Management API v4 TEST POST for signing required PCI questionnaires with template references and an individual legal-entity signer; 200 signed-document IDs are not PCI compliance or onboarding approval proof.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-termsofservice]] — 2026-11-03-captured LEM v4 TEST POST for a legal entity’s typed, language-specific Terms document; the stated JSON default conflicts with a JSON-labeled example whose decoded document begins `%PDF-1.4`. Retrieval is not acceptance or onboarding proof.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-pciquestionnaires-generatepcitemplates]] — 2026-11-03-captured Legal Entity Management API v4 TEST POST for sales-channel-based PCI questionnaire template generation; references/content do not establish signing or PCI compliance.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-acceptedtermsofservicedocument-termsofserviceacceptancereference]] — 2026-11-03-captured LEM API v4 TEST GET for an accepted Terms of Service document by legal-entity ID and Adyen acceptance reference; optional Base64 document readback is not a new acceptance, signatory check or onboarding approval.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-termsofservicestatus]] — 2026-11-03-captured Legal Entity Management API v4 TEST lookup of Terms of Service types still required for a legal entity; an empty returned array means none needed, while readback is not acceptance or capability approval.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-termsofserviceacceptanceinfos]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET for legal-entity Terms of Service acceptance records and signer/subject/reference identities; readback does not prove present validity, verification approval or product enablement.


- [[source-adyen-api-explorer-legalentity-latest-patch-legalentities-id-termsofservice-termsofservicedocumentid]] — 2026-11-03-captured Legal Entity Management API v4 TEST PATCH for recording Terms acceptance by a specified individual legal entity against a specified legal entity/document; returned acceptance details are not verification or capability approval.


- [[source-adyen-api-explorer-legalentity-latest-delete-documents-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST DELETE reference for a document ID and `204` response; it does not state the effect on verification or capability decisions.


- [[source-adyen-api-explorer-legalentity-latest-patch-documents-id]] — 2026-11-03-captured LEM API v4 TEST document PATCH by document ID, with required description/type, optional Base64 attachments, photo-ID side/page limits and TEST-only suberror header; `200` is update evidence, not verification approval.


- [[source-adyen-api-explorer-legalentity-latest-patch-transferinstruments-id]] — 2026-11-03-captured LEM v4 TEST PATCH for a legal-entity-owned bank-account transfer instrument, with request-body table marking bankAccount, legalEntityId and type required (whole-body requiredness unstated), TEST-only verification-code header and rate limits; update success is separate from verification or payout proof.


- [[source-adyen-api-explorer-legalentity-latest-get-documents-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET document readback by ID with optional `skipContent`; a returned document is not verification or compliance approval.


- [[source-adyen-api-explorer-legalentity-latest-patch-businesslines-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST PATCH for a business line, including service-conditional sales-channel and source-of-funds fields; 200 readback does not prove verification or capability approval.

> [!warning] Contradiction
> The PATCH table requires `sourceOfFunds.amount` for `type: business`, while its banking/business 200 example omits that amount. The example does not resolve the conditional requirement. [[source-adyen-api-explorer-legalentity-latest-patch-businesslines-id]]


- [[source-adyen-api-explorer-legalentity-latest-delete-businesslines-id]] — 2026-11-03-captured LEM API v4 TEST DELETE for a business line; removal spans all linked merchant accounts and can affect linked payment-method use, with no propagation timing specified.


- [[source-adyen-api-explorer-legalentity-latest-get-businesslines-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET for one business line's legal-entity owner, industry, service and conditional source-of-funds detail; readback does not prove verification approval.

> [!warning] Contradiction
> This source requires `sourceOfFunds.amount` when `type` is `business`, but its banking business-line example omits it. The example does not resolve the conditional requirement. [[source-adyen-api-explorer-legalentity-latest-get-businesslines-id]]


- [[source-adyen-api-explorer-legalentity-latest-delete-transferinstruments-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST DELETE reference for a transfer-instrument ID, with 204 success and distinct live/test/failed-request limits; the separate Platforms guide says deletion is irreversible and future payouts using the deleted ID fail.


- [[source-adyen-api-explorer-legalentity-latest-get-transferinstruments-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET reference for a legal-entity-owned transfer instrument and optional capability/verification details; readback is not payout or bank-receipt proof.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-checkverificationerrors]] — 2026-11-03-captured LEM API v4 TEST POST for legal-entity and supporting-entity verification errors, with distinct live/test/failed-request rate limits; returned problems or remediation suggestions are not verification approval.

> [!warning] Contradiction
> The source table types `capabilities` as an array of strings and the example uses strings, while the same field description calls them key-value pairs with object values. The snapshot does not reconcile the shape. [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-checkverificationerrors]]


- [[source-adyen-api-explorer-legalentity-latest-patch-legalentities-id]] — 2026-11-03-captured LEM API v4 TEST legal-entity PATCH: type-only change requests and whole-array association replacement, with separate requested/allowed verification states; the top-level type enum omits its conditional unincorporated-partnership branch, and `200`/ID is not approval.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-requestperiodicreview]] — 2026-11-03-captured Legal Entity Management API v4 TEST POST for requesting a user's legal-entity periodic review; bodyless 204 does not report the review outcome or capability approval.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-confirmdatareview]] — 2026-11-03-captured Legal Entity Management API v4 TEST POST for reporting a user's legal-entity data-review confirmation; the optional receipt timestamp is not Adyen verification or capability approval.


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-businesslines]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET for a legal entity's business lines, service, industry and conditional source-of-funds fields; readback does not confirm verification or capability approval.

> [!warning] Contradiction
> The source table requires `sourceOfFunds.amount` for `type: business`, but its sample banking business line omits it. The example does not resolve the conditional requirement. [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id-businesslines]]


- [[source-adyen-api-explorer-legalentity-latest-get-legalentities-id]] — 2026-11-03-captured Legal Entity Management API v4 TEST GET readback by legal-entity ID, including requested versus allowed capabilities and verification status; a 200 is not capability approval or payment proof.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-scadevices-deviceid]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH reference for finishing Authentication SDK-based SCA device registration; its `200` registration result is distinct from resource association or a completed authentication.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceplatforms-balanceplatformid-webhooks-webhookid-settings]] — 2026-11-02-captured Balance Platform API v2 TEST reference for creating hierarchical balance-webhook threshold settings by currency and target; a 200 configuration response is not webhook delivery or financial movement.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-paymentinstruments-id]] — 2026-11-02-captured Balance Platform API v2 TEST payment-instrument PATCH reference: active instruments are status-only, inactive cards can change balance account, and closure is irreversible; the generic `Inactive or Requested` 422 example conflicts with operation prose and request enum.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-balanceaccounts-balanceaccountid-sweeps-sweepid]] — 2026-11-02-captured Balance Platform API v2 TEST PATCH for a balance-account sweep configuration; omitted-field versus active/zero/push defaults wording conflicts, and a 200 resource response is not transfer or payout proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-sweeps-sweepid-executions]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /balanceAccounts/{balanceAccountId}/sweeps/{sweepId}/executions for listing a balance account’s custom payout schedule executions.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceaccounts-balanceaccountid-sweeps-sweepid]] — 2026-11-02-captured Balance Platform API v2 TEST DELETE reference for a balance-account sweep configuration with 204/no success body; deletion does not prove transfer cancellation, payout or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-sweeps-sweepid]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for one balance-account sweep configuration, including direction, schedule, threshold, counterparty and priority fields; readback is not execution or bank-receipt proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-sweeps]] — 2026-11-02-captured Balance Platform API v2 TEST paginated read of a balance account's sweep configurations, directions and scheduling fields; readback does not establish transfer execution, booking or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-balanceplatformid-payoutschedules]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference for GET /balancePlatforms/{balancePlatformId}/payoutSchedules lists managed payout schedules with required userSettlementTime and optional userSettlementTimeZone in each result.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceaccounts-balanceaccountid-payoutschedules-id]] — 2026-11-02-captured Balance Platform API v2 TEST 204 DELETE reference for removing a managed payout schedule from a balance account; removal is separate from platform configuration and transfer outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-balanceaccountid-payoutschedules]] — 2026-11-02-captured Balance Platform API v2 TEST reference for applying an existing platform managed payout schedule to a balance account, with separate schedule, account and transfer-instrument IDs; configuration success is not payout execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-payoutschedules-id]] — 2026-11-02-captured Balance Platform API v2 test-server GET reference for one balance account managed payout schedule; configuration read does not prove execution, booking or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-payoutschedules]] — 2026-11-02-captured Balance Platform API v2 TEST GET list of configured managed payout schedules on a balance account, with currency filtering and pagination; readback is not payout execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-balanceaccountid-sweeps]] — 2026-11-02-captured Balance Platform API v2 TEST sweep-configuration creation reference for balance-account pull/push schedules and thresholds; creation does not prove transfer execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-payoutschedules-id-executions]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /balanceAccounts/{balanceAccountId}/payoutSchedules/{id}/executions for retrieving attempts under one balance account’s managed payout schedule.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-balanceaccounts-balanceaccountid-payoutschedules-id]] — 2026-11-02-captured Balance Platform API v2 TEST PATCH reference for an applied managed payout schedule's optional settings and retained-funds gate; request/response beneficiary-reference character descriptions differ, and configuration success is not payout execution.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for a balance-account resource and its balance fields; its `pendingAvailable` formula conflicts with a worked balance-types example, so readback does not establish an executable calculation or financial outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-balanceplatformid-payoutschedules-id]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference for GET of one platform-level managed payout schedule marks userSettlementTimeZone optional in the 200 response while userSettlementTime remains required.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-balanceplatformid-webhooks-webhookid-settings-settingid]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for one Balance webhook setting's status, target and currency; readback does not prove delivery of an alert or payment.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceplatforms-balanceplatformid-webhooks-webhookid-settings-settingid]] — 2026-11-02-captured Balance Platform API v2 TEST DELETE reference for a balance-webhook trigger setting, with 204/no content; its 404 text oddly says a payment was not found, so that wording is not evidence of payment deletion.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transactionrules]] — 2026-12-27 · The December 27, 2026 Balance Platform API v2 TEST reference documents GET /balanceAccounts/{id}/transactionRules for retrieving rules associated with one balance account.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-balanceaccounts-id]] — 2026-11-02-captured Balance Platform API v2 TEST PATCH reference for balance-account settings/status updates, metadata omission deletion and conditional payout configuration; update response is not financial-outcome proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id-taxformsummary]] — 2026-11-02-captured Balance Platform API v2 TEST summary read for an account holder's US1099k or US1099nec forms, listing legal-entity IDs and available tax years; summary presence does not prove filing, delivery, tax calculation or financial movement.


- [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id-taxforms]] — 2026-11-02-captured Balance Platform API v2 test-server GET reference for generating a US account-holder tax form with required year and form type; returned Base64 content does not establish tax filing or financial outcomes.


- [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id-balanceaccounts]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for a paginated account-holder balance-account list; readback does not prove financial movement or live eligibility.


- [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id]] — 2026-11-02-captured Balance Platform API v2 TEST GET account-holder readback for identity, capabilities, verification and lifecycle status; readback is not capability approval or financial-outcome proof.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-accountholders-id]] — 2026-11-02-captured Balance Platform API v2 TEST `PATCH /accountHolders/{id}` reference for partial holder updates, metadata replacement, capability request versus allowance, and final closed status; a successful resource update does not prove capability approval or financial movement.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id-accountholders]] — 2026-11-02-captured Balance Platform API v2 TEST reference for a paginated list of one platform's account holders, IDs and reported capability/status fields; listing does not establish capability approval, payment or payout outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for reading a balance-platform resource by ID and its optional status; readback is not an operation or financial outcome.


- [[source-adyen-api-explorer-payment-webhooks-latest-post-balanceplatform-payment-created]] — 2026-09-15-captured, deprecated Payment webhooks v1 request event for authorisation, refund or transfer initiation; actual movement belongs to subsequent transfer events, and `2xx` is only webhook acceptance.


- [[source-adyen-api-explorer-payment-webhooks-latest-post-balanceplatform-payment-updated]] — 2026-09-15-captured deprecated Payment webhook reference for an authorisation update, including original-payment correlation, type-specific statuses and partial-modification examples; use the separate accounting-webhook route for current integrations.


- [[source-adyen-api-explorer-payment-webhooks-latest-post-balanceplatform-outgoingtransfer-updated]] — 2026-09-15-captured deprecated Payment webhooks v1 outgoing-transfer update reference, with original resource `data.id`, confirmed/sent-out/failed statuses and HTTP 2xx receipt acceptance; distinguish newer Transfer/Transaction webhooks.


- [[source-adyen-api-explorer-payment-webhooks-latest-post-balanceplatform-incomingtransfer-updated]] — 2026-09-15-captured deprecated Payment webhooks v1 incoming-transfer update for funds added by refund or transfer, with `data.id` resource correlation, event-specific `Refunded`/`IncomingTransfer` status and separate 2xx receipt; use Transfer accounting webhooks for the replacement family.


- [[source-adyen-api-explorer-payment-webhooks-latest-post-balanceplatform-incomingtransfer-created]] — 2026-09-15-captured deprecated Payment webhooks `incomingTransfer.created` reference for pending refund/funds-transfer incoming events, `paymentId` linkage and 2xx receiver acceptance; the separate family overview directs migration to accounting webhooks.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-settlementdelay-updated]] — 2026-09-15-captured Managed Risk webhook for an account-holder payout settlement-delay update by payment method and reason; receiver 2xx acknowledgement does not prove fund availability or payout.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-settlementdelay-lifted]] — 2026-09-15-captured Managed Risk event for lifting an account holder's payout settlement delay, with reason and optional timing fields; webhook receipt does not prove payout execution or bank receipt.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-rollingreserve-updated]] — 2026-09-15-captured Managed Risk webhook reference for an account-holder rolling-reserve policy update affecting payouts, with percentage/holding-period fields and receiver acceptance.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-balance-block-released]] — 2026-12-27 · The 2026-12-27 Managed Risk Webhooks latest reference marks Adyen’s blocked-funds release notification POST balancePlatform.managedRisk.balance.block.released as deprecated and directs subscribers to Balance Webhooks v1 balancePlatform.balanceAccount.balance.block.released.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-rollingreserve-lifted]] — 2026-09-15-captured managed-risk webhook for lifting a rolling reserve policy from an account holder's payouts; event receipt does not prove a payout or bank receipt.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-rollingreserve-applied]] — 2026-09-15-captured managed-risk webhook reference for an account-holder payout rolling-reserve policy, with required percentage/release-period fields and separate HTTP 2xx receipt acceptance.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-reservewaiver-removed]] — 2026-09-15-captured Managed Risk webhook reference for a removed account-holder reserve waiver, after which reserves are withheld from payouts again; the event and receiver acknowledgment do not report a withheld amount or payout result.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-post-balanceplatform-managedrisk-reservewaiver-applied]] — 2026-09-15-captured managed-risk webhook for an account-holder reserve waiver that stops reserves being withheld from that holder's payouts; receiver 2xx accepts the event, not a payout result.


- [[source-adyen-api-explorer-managed-risk-webhooks-latest-overview]] — 2026-09-15-captured Managed risk webhooks v1 catalog for Adyen adjustments to account-holder payout risk measures, naming settlement-delay, rolling-reserve and reserve-waiver event routes; endpoint payload and outcome details belong to child references.


- [[source-adyen-api-explorer-onboarding-on-invite-webhooks-latest-post-balanceplatform-accountholder-onboarded]] — 2026-09-15-captured onboarding-on-invite account-holder-onboarded webhook reference for created resource IDs and optional capability state; receipt and onboarding do not prove verification or payment/payout completion.


- [[source-adyen-api-explorer-negative-balance-compensation-warning-webhooks-latest-post-balanceplatform-negativebalancecompensationwarning-scheduled]] — 2026-09-15-captured negative-balance compensation warning webhook for a future conditional liable-account transfer; prose says 20 or more negative days but TEST example dates show about three days, so timing needs verification and warning is not money-movement proof.


- [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-updated]] — 2026-12-27 · The December 27, 2026 Adyen Transfer webhooks latest reference describes POST balancePlatform.transfer.updated notifications for transfer status changes, including internal transfer examples and delivery acknowledgement.


- [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-created]] — 2026-12-27 · The 2026-12-27 Adyen Transfer webhooks reference describes the POST balancePlatform.transfer.created notification for platform fund movements and how the receiver acknowledges delivery.


- [[source-adyen-api-explorer-transaction-webhooks-latest-post-balanceplatform-transaction-created]] — 2026-09-15-captured balance-account transaction-created event schema and test examples for outgoing bank and incoming internal legs; booking is separate from external receipt.


- [[source-adyen-api-explorer-transaction-webhooks-latest-overview]] — 2026-09-15-captured v4 Transaction webhook overview for booked balance-account transaction information and the single created-event route; consult the event contract for ledger-entry fields.


- [[source-adyen-api-explorer-balance-webhooks-latest-post-balanceplatform-balanceaccount-balance-updated]] — 2026-09-15-captured Balance webhook contract for a balance account reaching or falling below a configured balance-type threshold; available, settled, pending and reserved fields are distinct, and the alert is not a transaction or payout result.


- [[source-adyen-api-explorer-balance-webhooks-latest-overview]] — 2026-09-15-captured Balance webhook v1 overview for platform, account-holder and single balance-account condition scopes, plus two event routes; notification does not prove funds movement.


- [[source-adyen-api-explorer-transfer-webhooks-latest-overview]] — 2026-09-15-captured Transfer webhooks v4 family overview and created/updated endpoint route; detailed transfer state belongs to child contracts.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-score-triggered]] — 2026-09-15-captured opt-in Score account-holder signal event with optional score, signal and automated-action fields; example values are not fraud, verification or payout proof.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceplatformpayoutschedule-updated]] — 2026-09-15-captured webhook for a managed payout schedule updated on the balance platform; optional frequency, amount and retained-funds fields describe settings, not execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweep-updated]] — 2026-09-15-captured Balance Platform incoming sweep-configuration-updated webhook reference covering account/sweep identities, direction, status and threshold fields; `2xx` acceptance is not transfer execution or bank-receipt proof.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutscheduleexecution-succeeded]] — 2026-09-15-captured Balance Platform incoming managed payout-schedule execution-succeeded webhook reference; its optional transfer ID and 2xx acceptance do not establish bank receipt.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceplatformpayoutschedule-deleted]] — Balance-platform payout-schedule deletion webhook reference; deletion event does not state applied-account effects or prove payout outcome (captured 2026-09-15).


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutscheduleexecution-failed]] — 2026-09-15-captured incoming Balance Platform failed managed-payout-schedule execution event reference, with optional account/schedule/transfer IDs and reason detail; failure does not prove a created transfer or bank movement.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceplatformpayoutschedule-created]] — 2026-09-15-captured Balance Platform managed payout schedule creation webhook POST reference for platform-level defaults and limits; creation does not prove account application or payout execution.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweep-deleted]] — 2026-09-15-captured sweep deletion webhook; the sample's active sweep status is payload context, not proof that a deleted configuration remains active or funds moved.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountsweep-created]] — 2026-09-15-captured push/pull balance-account sweep configuration creation webhook, separate from later transfer execution and booked funds.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutschedule-deleted]] — 2026-09-15-captured Balance Platform incoming webhook reference for successful removal of a managed payout schedule from a balance account; configuration deletion is not payout execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutscheduleautoapplication-failed]] — 2026-09-15-captured managed payout schedule automatic-application failure webhook for a balance account; optional reason and resource IDs do not establish payout execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutschedule-updated]] — Configuration webhooks v2 reference for a successfully updated managed payout schedule on a balance account; schedule configuration does not prove payout execution or bank receipt (captured 2026-09-15).


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccountpayoutschedule-created]] — 2026-09-15-captured Balance Platform managed payout schedule creation webhook POST reference, with optional schedule fields and 2xx acknowledgment; creation is not payout execution or bank-receipt evidence.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccount-updated]] — 2026-09-15-captured Balance Platform `balancePlatform.balanceAccount.updated` incoming webhook reference for a successfully updated balance-account resource; its payload and `2xx` acknowledgment do not prove a financial movement.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccount-recurringtopup-deleted]] — 2026-09-15-captured recurring-top-up configuration deletion webhook, separate from a funded top-up transfer and from the scheduled-top-up sweep guide's configuration surface.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-accountholder-created]] — 2026-09-15-captured account-holder-created webhook reference for resource IDs, legal-entity verification context and optional status/capability fields; creation is not capability approval.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccount-recurringtopup-created]] — 2026-09-15-captured Balance Platform incoming recurring-top-up-created Configuration webhook contract for a balance account; required configuration fields and status are distinct from a triggered transfer or booked credit.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-accountholder-updated]] — 2026-09-15-captured incoming Balance Platform account-holder update webhook reference for holder/legal-entity identities, optional capability and status detail, and separate verification state; an event is not capability approval or payout proof.


- [[source-adyen-api-explorer-legalentity-latest-post-legalentities]] — 2026-12-27 · The December 27, 2026 Legal Entity Management API v4 TEST reference covers POST /legalEntities for creating a platform user's legal entity and interpreting capability verification results.


- [[source-adyen-api-explorer-legalentity-latest-post-transferinstruments]] — 2026-09-15-captured Legal Entity Management API v4 test-server `POST /transferInstruments` reference for creating a legal-entity-owned bank-account resource; separate verification must pass before funds can be sent to it.


- [[source-adyen-api-explorer-legalentity-latest-post-documents]] — 2026-09-15-captured Legal Entity Management API v4 TEST document-upload schema for requested verification evidence, with owner/type, ID-side, page and rate limits; upload success is not verification approval.


- [[source-adyen-api-explorer-legalentity-latest-post-businesslines]] — 2026-09-15-captured LEM API v4 test-server `POST /businessLines` reference for legal-entity-linked, service-specific industry/source-of-funds creation; a returned business-line ID is not verification approval.


- [[source-adyen-api-explorer-legalentity-latest-get-themes]] — 2026-09-15-captured Legal Entity Management API v4 TEST `GET /themes` list reference for hosted-onboarding presentation themes, optional page links and captured rate limits; listing does not apply a theme or establish verification approval.


- [[source-adyen-api-explorer-legalentity-latest-overview]] — 2026-09-15-captured Legal Entity Management API v4 overview for API-key/test-live access, dated rate limits and verification-related endpoint navigation; existing Platforms legal-entity guidance is v3 and route listings do not prove verification or endpoint outcomes.


- [[source-adyen-api-explorer-transfers-latest-post-transfers-cancel]] — 2026-09-15-captured Transfers API v4 TEST cancellation-request reference for transfers under additional review, requiring TransferService Approve and account-holder capabilities; 200/empty body precedes webhook outcome.


- [[source-adyen-api-explorer-transfers-latest-post-transfers-approve]] — 2026-09-15-captured Transfers API v4 TEST `POST /transfers/approve` reference for initiating approval of reviewed transfers, with role/capability gates and webhook outcome; HTTP 200 is not final transfer or bank-receipt proof.


- [[source-adyen-api-explorer-transfers-latest-post-transfers]] — 2026-12-27 · The 2026-12-27 Adyen Transfers API v4 test reference covers initiating funds transfers through POST /transfers and interpreting responses alongside webhook outcomes.


- [[source-adyen-api-explorer-transfers-latest-get-transfers]] — 2026-12-27 · The December 27, 2026 Transfers API v4 test-server reference documents GET /transfers for listing transfers by balance account, account holder or balance platform within a creation-date range.


- [[source-adyen-api-explorer-transfers-latest-post-cashouts]] — 2026-09-15-captured Transfers API v4 TEST `POST /cashouts` request/response schema for optional transfer-instrument payout and repayment/fee references; a 200 response is not settled funds or bank-credit proof.


- [[source-adyen-api-explorer-transfers-latest-overview]] — 2026-12-27 · The December 27, 2026 Transfers API v4 overview covers API access and routes for platform and marketplace payouts, business bank account transfers and Capital grants.


- [[source-adyen-api-explorer-balanceplatform-latest-post-validatebankaccountidentification]] — 2026-09-15-captured Balance Platform API v2 TEST `POST /validateBankAccountIdentification` reference for a pre-transfer or pre-instrument bank-detail check; it does not prove account ownership, verified instrument status or funds delivery.


- [[source-adyen-api-explorer-balanceplatform-latest-post-transferroutes-calculate]] — 2026-09-15-captured Configuration API v2 route-calculation reference for bank-transfer priorities and requirements before a separate transfer request; sample requirements and unrelated payment-instrument error examples do not establish live availability or funds movement.


- [[source-adyen-api-explorer-balanceplatform-latest-post-scadevices]] — 2026-09-15-captured Balance Platform API v2 test-server `POST /scaDevices` reference for beginning Authentication SDK-based SCA device registration; `201` creates a resource but the device is not yet ready for use.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts]] — 2026-09-15-captured Balance Platform API v2 TEST `POST /balanceAccounts` creation reference for an account-holder-linked balance account, with immutable default currency and conditional settlement-delay configuration; response examples are not funding or payout proof.


- [[source-adyen-api-explorer-balanceplatform-latest-overview]] — 2026-12-27 · The 2026-12-27 Configuration API v2 overview covers balance-platform authentication and resource routes, including GET /balanceAccounts/{balanceAccountId}/sweeps/{sweepId}/executions for viewing custom payout schedule executions.


- [[source-adyen-api-explorer-balanceplatform-latest-post-accountholders]] — 2026-09-15-captured Balance Platform API v2 POST account-holder creation reference, with legal-entity link, conditional balance-platform selector and separate capability verification.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-scaassociations]] — 2026-09-15-captured Balance Platform API v2 test-server `PATCH /scaAssociations` reference for approving a previously created pending SCA device association; approval does not establish a separate authentication or financial outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-scaassociations]] — 2026-09-15-captured Balance Platform API v2 test-server GET reference for paginated SCA device associations by account holder, legal entity or payment instrument, including reported active/pending-approval status; readback is not device approval or live access proof.


- [[source-adyen-docs-payment-methods-paypal-setup-paypal-marketplaces]] — 2026-12-27 · The 2026-12-27 guide covers online PayPal setup for marketplaces using Adyen for Platforms and excludes Classic Platforms.


- [[source-adyen-docs-adyen-for-platforms-model]] — 2026-09-15 Adyen for Platforms model-selection guide comparing Marketplace and Platform shopper interaction and capabilities, with a Classic-to-balance-platform upgrade decision branch.


- [[source-adyen-docs-marketplaces-verification-requirements-reference-additional-products-brand-specific-industry-codes]] — 2026-09-15 Marketplace-path brand-specific IC/MCC classification and conditional industry-approval contact guide; pinned export lacks the promised accepted-code values and proves no approval or business-account eligibility.


- [[source-adyen-docs-marketplaces-verification-requirements-reference-additional-products-industry-codes]] — 2026-09-15 Marketplace IC/MCC selection and conditional approval-contact reference; pinned export omits the accepted-code list, so it cannot establish code or business-account eligibility.


- [[source-adyen-docs-payouts-payout-service-balance-updates]] — 2026-09-15 Payout Service-path pilot Balance webhook overview for platform/holder/account scopes, subscription/settings route and inheritance/override hierarchy; compound-condition all-versus-any wording remains unresolved in linked setup guidance.


- [[source-adyen-docs-marketplaces-us-tax-forms]] — 2026-09-15 Marketplace-path US direct-payout 1099-K filing-scope and platform retrieval/PDF-delivery guide; 2025 AND-versus-OR threshold wording conflicts, and title's 1099-NEC lacks body procedure.


- [[source-adyen-docs-payouts-payout-service-balance-updates-configure-balance-webhook]] — 2026-09-15 Payout Service-path pilot Balance webhook setup for balance-platform targets, Customer Area/Configuration API roles and 20-by-20 limits; all-versus-any condition wording and example endpoint/method links conflict.


- [[source-adyen-docs-payouts-payout-service-balance-types]] — 2026-09-15 Payout Service-path per-currency balance-type definitions and viewing routes, with unresolved Available and Pending available formula-versus-example conflicts; not payout or bank-receipt proof.


- [[source-adyen-docs-marketplaces-identify-account-holder-risk]] — 2026-09-15 Marketplace Score overview for platform-user signals, weighted scores, linked-account grouping, marketplace-selected controls and limited device-data pilot; future rollout and high scores are not enablement or fraud proof.


- [[source-adyen-docs-marketplaces-manage-account-holder-risk]] — 2020-modified, 2026-09-15-captured Marketplace Score guide for role-gated account-holder cases, risk rules, payout controls, permanent identity exclusions and conditional webhooks; dated rollout and flags are not access or fraud proof.


- [[source-adyen-docs-payouts-payout-service-getting-paid-transfer-routes]] — 2023-modified, 2026-09-15-captured Platforms-prerequisite Configuration API guide to calculating bank transfer routes by country or counterparty before a payout; route results and example limits are not transfer or bank-receipt proof.


- [[source-adyen-docs-marketplaces-us-tax-forms-edelivery-consent]] — 2026-09-15 Marketplace US direct-payout 1099-K electronic-only consent guide for client preference UI, LEM check/set calls, revocation route and dated registration deadline; platform delivery/access remains separate from consent registration.


- [[source-adyen-docs-marketplaces-onboard-users-onboarding-versions-onboarding-v4]] — 2025-modified, 2026-09-15-captured Marketplace-path onboarding v4 change guide for hosted/API-only field validation, entity/country exceptions, LEM document responses and verification-error routing; no approval or capability proof.


- [[source-adyen-docs-payouts-payout-service-getting-paid-payout-webhooks]] — 2023-modified, 2026-09-15-captured Payout Service Transfer-webhook guide for source-account debit versus bank tracking, instant credit, failure/return and blocked-instrument limits; distinct from legacy Payout API and Marketplace/Platforms routes.


- [[source-adyen-docs-marketplaces-top-up-balance-account]] — 2026-09-15 Marketplace overview defining user/liable balance-account top-ups as incoming external transfers and routing scheduled, on-demand and webhook detail; initiation is not booked-credit proof.


- [[source-adyen-docs-marketplaces-transfer-transactions]] — 2026-09-15 Marketplace-path balance-platform tracking hub for transfer statuses, webhook/API routes and failed/refused/returned handling; booked source debit is not recipient-bank proof.


- [[source-adyen-docs-marketplaces-balance-updates]] — 2026-09-15 Marketplace pilot Balance webhook overview for platform/holder/account notification scope, subscription/settings route and inheritance; all-versus-any compound-condition wording remains unresolved.


- [[source-adyen-docs-marketplaces-balance-updates-use-cases]] — 2026-09-15 pilot Marketplace Balance webhook TEST examples for platform, account-holder and individual-account thresholds; JPY 1,000 prose versus 100000 setting needs verification, and sample account-target event omits balanceAccountId.


- [[source-adyen-docs-marketplaces-balance-updates-configure-balance-webhook]] — 2026-09-15 Marketplace pilot Balance webhook setup for platform/account-holder/account scopes, role and 20-by-20 limits; condition all-versus-any wording conflicts.


- [[source-adyen-docs-marketplaces-balance-updates-manage-balance-webhook]] — 2026-09-15 pilot Marketplace-path balance-notification setting lifecycle for platform, holder or account targets; clearing a final condition widens alerts and is distinct from inactive or DELETE.


- [[source-adyen-docs-marketplaces-transfer-transactions-track-webhooks]] — 2026-09-15 Marketplace-path Transaction webhook guide for booked balance-account debits/credits across internal/external transfers, distinct from Transfer status and bank receipt.


- [[source-adyen-docs-marketplaces-top-up-balance-account-scheduled-top-ups]] — 2026-09-15 Marketplace Configuration API pull-sweep guide for verified-bank, region-gated balance-triggered top-ups; default-active configuration precedes asynchronous transfer/credit outcome.


- [[source-adyen-docs-marketplaces-transfer-transactions-track-api]] — 2026-09-15 Marketplace Transfers API transaction-query guide for scoped/paged balance-account rows, signed incoming/outgoing amounts, pending/booked and booking/value dates; sample IDs and internal amounts conflict.


- [[source-adyen-docs-marketplaces-view-transfers-details]] — 2019-modified, 2026-09-15-captured Marketplace Customer Area/Transfers API guide for list/detail transfer reads, status/event inspection and webhook tracking; list-query examples conflict with stated filters and booked bank example does not prove receipt.


- [[source-adyen-docs-marketplaces-view-payout-transfers-details]] — 2026-09-15 Marketplace-path Customer Area/Transfers API guide to payout-transfer lists, details and instruction-only confirmation letters, with list-request example conflicts.


- [[source-adyen-docs-marketplaces-top-up-balance-account-top-up-webhooks]] — 2026-09-15 Marketplace scheduled/on-demand top-up webhook guide for separate incoming credit and outgoing fee legs, transfer stages and booked transaction events; fee sample IDs conflict.


- [[source-adyen-docs-marketplaces-top-up-balance-account-on-demand-top-ups]] — 2026-09-15 Marketplace user-funded Checkout `/payments` on-demand top-up guide for verified-bank or other-method funding, TopUp split booking, region/capability/direct-debit gates and asynchronous credit tracking.


- [[source-adyen-docs-marketplaces-balance-types]] — 2026-09-15 Marketplace per-currency balance-type definitions and viewing routes, with unresolved Available and Pending available formula-versus-example conflicts.


- [[source-adyen-docs-marketplaces-payment-methods]] — 2026-09-15 Marketplace payment-method family catalog and Customer Area add/manage routes; listed support does not prove merchant configuration, channel availability or payment success.


- [[source-adyen-docs-marketplaces-payment-methods-manage-payment-methods-customer-area]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide covers merchant-account payment method management in Customer Area and currency configuration through the Management API.


- [[source-adyen-docs-marketplaces-payment-methods-add-payment-methods]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide covers Customer Area payment method requests for a whole merchant account or selected stores.


- [[source-adyen-docs-marketplaces-cash-out-instantly]] — 2026-12-27 · Adyen Marketplace CashOut overview for accessing pending available funds before settlement, with optional instant payout to a user's transfer instrument.


- [[source-adyen-docs-marketplaces-settle-funds]] — 2026-09-15 Marketplace-path sales-day net-settlement guide for captured batches, contractual/custom delays, method-specific pass-through exceptions and 30-day reversal; settled balance is not bank receipt.


- [[source-adyen-docs-marketplaces-settle-funds-pass-through-settlement]] — 2020-modified, 2026-09-15-captured deprecated Marketplace pass-through settlement guide for scheme/method-dependent batches, working-day timing, adjustments, payment-level reconciliation and existing-account revert PATCH; default/revert text does not establish new-integration eligibility.


- [[source-adyen-docs-marketplaces-custom-payouts-configure-settlement-delay]] — 2026-09-15 Marketplace Configuration API guide for per-balance-account settlement-delay override, 1-day approval and managed-schedule limits, plus conditional closing-time preservation.


- [[source-adyen-docs-marketplaces-settle-funds-configure-closing-time]] — 2026-09-15 Marketplace balance-account local sales-day cutoff guide for 00:00–07:00 hourly settings, conditional settlement delay and method-schedule exceptions; sample timing values conflict.


- [[source-adyen-docs-marketplaces-custom-payouts-scheduled-payouts-view-custom-payout-executions]] — 2026-09-15-captured Marketplace guide for role-gated custom-schedule execution records, success-to-transfer ID, skip/failure reasons and optional disabling; execution is distinct from bank receipt, and sample fields/codes conflict.


- [[source-adyen-docs-marketplaces-payment-methods-manage-payment-methods-api]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide covers managing merchant-account payment method settings through the Management API, including currency changes for store-level configurations.

- [[source-adyen-docs-marketplaces-payment-methods-manage-payment-methods]] — 2026-09-15 Marketplace overview routing merchant-account payment-method listing, detail, region/currency edits and user activation to Customer Area or Management API procedures.



- [[source-adyen-docs-marketplaces-managed-payouts-view-payout-executions]] — 2026-09-15 Marketplace-path managed-schedule execution read for Sent/Not sent/Failed, reason codes and success-to-transfer ID; TEST skip/result and failure-code examples conflict, and execution is not bank receipt.


- [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-request]] — 2020-modified, 2026-09-15-captured Marketplace `/cashouts` request guide for pending-balance availability, optional instrument payout and fee, capability/route checks, asynchronous webhooks and failure reversal; request/response examples conflict on instrument placement and fee amount.


- [[source-adyen-docs-marketplaces-payout-amount]] — 2026-09-15-captured Marketplace payout-cap guide for default available versus platform-wide current-balance configuration, reserve collateral/failure and later release or 30-day internal transfer; calculation is not bank-receipt proof.


- [[source-adyen-docs-marketplaces-payout-descriptions]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide covers bank statement descriptors for managed and custom scheduled payouts, on-demand payouts and Cashout.


- [[source-adyen-docs-marketplaces-custom-payouts-on-demand-payouts-approve-cancel-payouts]] — 2020-modified, 2026-09-15-captured Marketplace-path Transfers API guide for pending on-demand payout review, 500-ID approve/cancel batches, 30-day expiry and webhook review states; approval does not prove bank receipt.


- [[source-adyen-docs-marketplaces-custom-payouts]] — 2023-modified, 2026-09-15-captured Marketplace-path custom-payout overview for verified user-bank scheduled/on-demand transfers, role/capability and country/priority limits, with cross-border format and cutoff-table conflicts; request paths do not prove bank receipt.


- [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-webhooks]] — 2020-modified, 2026-09-15-captured Marketplace cashout webhook guide for four transfer legs, optional fee and bank payout, repayment timing, and distinct booked/credited evidence; TEST sample envelopes and request shape differ.


- [[source-adyen-docs-marketplaces-custom-payouts-on-demand-payouts]] — 2026-12-27 · Adyen Marketplaces documents on-demand payouts to a user's verified bank account through Customer Area or the Transfers API.


- [[source-adyen-docs-marketplaces-transaction-fees]] — 2023-modified, 2026-09-15-captured Marketplace fee-allocation guide for liable/user booking, granular-over-aggregate split precedence, per-split reconciliation and inconsistent test examples.


- [[source-adyen-docs-marketplaces-multi-pay-in-refunds]] — 2026-12-27 · The December 27 Adyen Marketplaces guide explains how to refund third-party multi pay-in payments settled into users' balance accounts.


- [[source-adyen-docs-marketplaces-payout-webhooks]] — 2023-modified, 2026-09-15-captured Marketplace bank-payout Transfer webhook guide for request/reservation/booking versus bank tracking, credit, failure and return; includes insufficient-balance and blocked-bank-account limits.


- [[source-adyen-docs-marketplaces-custom-payouts-scheduled-payouts]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide covers configuring and tracking custom scheduled balance-account payouts to users' verified bank accounts.


- [[source-adyen-docs-marketplaces-managed-payouts-use-managed-payouts]] — Marketplace managed payout schedule application and account-level lifecycle (webpage, 2026-10-21)


- [[source-adyen-docs-marketplaces-split-transactions-split-payments-at-capture]] — 2023-modified, 2026-09-15-captured Marketplace guide to capture-time split override, partial-capture and invalid-destination liable-account fallbacks, plus per-split webhook tracking; sample payloads are internally inconsistent and do not prove booked funds.


- [[source-adyen-docs-marketplaces-split-transactions-split-payments-at-authorization]] — 2023-modified, 2026-09-15-captured Marketplace online authorization-time split guide for user/liable booking, valid-capability and destination fallbacks, webhook tracking and capture override; sample leg identities differ.


- [[source-adyen-docs-marketplaces-multi-pay-in-payments]] — 2026-12-27 · Adyen’s 2026-12-27 Marketplaces multi pay-in guide covers allocating and reconciling individual payments processed by third-party pay-in partners.


- [[source-adyen-docs-marketplaces-split-transactions-split-chargebacks]] — 2023-modified, 2026-09-15-captured Marketplace disputed-amount booking guide for liable/user/ratio options, capture-over-payment precedence, invalid-target liable fallback and split-grain webhook tracking; samples have currency/account/status inconsistencies.


- [[source-adyen-docs-marketplaces-managed-payouts]] — 2022-modified, 2026-09-15-captured Marketplace managed-payout schedule overview for local same-country/currency balance-account payouts, Adyen-contact setup, settlement-delay limits and estimated ETAs; configuration is not execution or bank-receipt proof.


- [[source-adyen-docs-marketplaces-split-transactions]] — 2024-modified, 2026-09-15-captured Marketplace transaction-split guide for payment/capture/refund arrays, chargeback logic, split-type fields and liable-account fallback.


- [[source-adyen-docs-marketplaces-process-payments]] — 2023-modified, 2026-09-15-captured Marketplace online-payment overview for valid receive capability, user/liable split booking, full-liable fallbacks, illustrative USD pay-in-to-payout and webhook routes.


- [[source-adyen-docs-marketplaces-onboard-users-onboarding-steps]] — 2026-09-15 Marketplace onboarding-step filter export with Hosted/v4 selected but location and entity filters missing; no concrete requirements result is present.


- [[source-adyen-docs-marketplaces-account-structure-resources-legal-entity-management]] — 2026-09-15 Marketplace LEM resource orientation for user legal entities, transfer instruments and supporting documents as verification inputs before payment, payout or financial-product capabilities.


- [[source-adyen-docs-marketplaces-manage-access]] — 2023-modified, 2026-09-15-captured Marketplace Customer Area/team-access overview for admin email activation, role-assigned team users and separate payment/balance/financial-product credential routes; navigation is not operation-level grant proof.


- [[source-adyen-docs-marketplaces-manage-reserve-account]] — 2026-09-15 Marketplace reserve-account guide for liable-holder-linked collateral against transfer-caused negative user balances, distinct from refund/chargeback compensation.


- [[source-adyen-docs-marketplaces-manage-liable-accounts]] — 2026-09-15 Marketplace-owned main, incorrect-split and compensation liable-account roles, including failed-destination fallback and conditional negative-balance remedy timing.


- [[source-adyen-docs-marketplaces-onboard-users-components]] — 2024-modified, 2026-09-15-captured Marketplace onboarding-component overview for LEM v3/v4 legal entities and individual, Terms of Service and transfer-instrument UI routes; components cover only part of API-only onboarding.


- [[source-adyen-docs-marketplaces-manage-access-webservice-roles]] — 2023-modified, 2026-09-15-captured Marketplace-path balance-platform credential role matrix for BCL/PCI, optional Issuing and version-qualified Transfers API permissions.


- [[source-adyen-docs-marketplaces-verification-overview-verification-types]] — 2026-09-15 Marketplace upfront/staggered KYC guide with tier payout interruption and local-currency table; its staggered-default claim conflicts with general Platforms payment-facilitator-only guidance.


- [[source-adyen-docs-marketplaces-account-structure-resources]] — 2026-12-27 · The December 27, 2026 Adyen Marketplace account structure and resources guide maps merchant processing accounts to the balance platform and distinguishes user resources from the marketplace's liable resources.


- [[source-adyen-docs-marketplaces-account-structure-resources-marketplace-structure]] — 2026-12-27 · The 2026-12-27 Adyen Marketplaces guide illustrates regional account structure and the flow of a Netherlands online payment through EU settlement to payout.


- [[source-adyen-docs-marketplaces-account-structure-resources-financial-products]] — 2026-09-15 Marketplace account-resource example for optional products, with mutually exclusive regional-platform versus cross-region-seller-transfer constraints and distinct user balance-account roles.


- [[source-adyen-docs-marketplaces-kyc-verification-codes]] — 2021-modified, 2026-09-15-captured Marketplace-path Platforms/Issuing verification-code taxonomy, capability-problem retrieval routes and parent-action object/array example conflict.


- [[source-adyen-docs-marketplaces-verification-requirements-reference-additional-products]] — 2023-modified, 2026-09-15-captured Marketplace reference for financial-product FATCA/CRS self-certification, business-account industry codes and source-of-funds fields, with a US-business-bank-account exception and new-industry approval contact.


- [[source-adyen-docs-marketplaces-account-holder-status]] — 2026-09-15 Marketplace account-holder status guide for active/suspended/closed states, Adyen-only reversal and inheritance, and conditional post-settlement split routing by pay-in block; no transaction or payout proof.


- [[source-adyen-docs-marketplaces-onboard-users]] — 2024-modified, 2026-09-15-captured Marketplace Hosted versus API-only onboarding route, with hosted country/entity and instant-bank limits, v3/v4 features and resource-creation component option.


- [[source-adyen-docs-marketplaces-manage-balance-accounts]] — 2026-09-15 Marketplace Configuration API/Customer Area guide for user balance-account creation, lookup, update and permanent zero-balance closure; account-holder deactivation is separate.


- [[source-adyen-docs-marketplaces-manage-access-api-credentials-web-service]] — 2023-modified, 2026-09-15-captured Marketplace-path balance-platform web-service/LEM credential guide for roles, test/live separation, API-key versus basic-auth rotation and credential deactivation; possession is not a role-grant or operation proof.


- [[source-adyen-docs-marketplaces-onboard-users-onboarding-versions]] — 2025-modified, 2026-09-15-captured Marketplace v2-to-v4 hosted/API-only onboarding update guide, preserving delayed reverification, sunset gates and conflicting latest-stable/type wording.


- [[source-adyen-docs-marketplaces-kyc-insights]] — 2026-09-15 Marketplace-path KYC dashboard guide for role-gated daily cohort metrics, first-attempt/median-time definitions and historical error counts.


- [[source-adyen-docs-marketplaces-verification-overview]] — 2023-modified, 2026-09-15-captured Marketplace capability-verification overview for creation, data changes, tier moves and data reviews, with v3/v4 adjustable deadlines and asynchronous webhooks.


- [[source-adyen-docs-marketplaces-verification-overview-data-review-process]] — 2023-modified, 2026-09-15-captured Marketplace-path periodic data-review guide for review-required webhook/deadline, v3/v4 proactive eligibility, user confirmation and later valid/invalid result; confirmation alone is not verification approval.


- [[source-adyen-docs-marketplaces-verification-overview-capabilities]] — 2024-modified, 2026-09-15-captured Marketplace capability guide for default/additional requests, allowed/enabled gates, conditional product lists and deadline/re-verification exceptions.


- [[source-adyen-docs-marketplaces-onboard-users-customize-hosted-onboarding]] — 2024-modified, 2026-09-15-captured Marketplace/Platforms/Issuing hosted-onboarding theme, locale, settings, TEST-bank and sensitive internal-debug guide; UI state is not verification approval.


- [[source-adyen-docs-marketplaces-kyc-verification-codes-remediating-actions]] — 2021-modified, 2026-09-15-captured Marketplace-path Platforms/Issuing remediation-code catalog, including parent/suberror placement, conditional missing-data messages and unresolved duplicate `2_198` mapping.


- [[source-adyen-docs-marketplaces-onboard-users-terms-of-service]] — 2026-09-15 Marketplace custom-onboarding Terms of Service guide for requirement webhook, type lookup, document presentation, authorized individual acceptance and TEST/LIVE type distinction.


- [[source-adyen-docs-marketplaces-kyc-verification-codes-general-verification-errors]] — 2023-modified, 2026-09-15-captured Marketplace-path general KYC error-code lookup for Platforms/Issuing, including possible suberrors, missing-data/contract groups and two mismatched code-link anchors; no account-specific verification proof.


- [[source-adyen-docs-marketplaces-manage-account-holders]] — 2023-modified, 2026-09-15-captured Marketplace-path Balance Platform account-holder lifecycle, capability and KYC-view guide; retains closure/reactivation limits and payload-example mismatches.


- [[source-adyen-docs-marketplaces-manage-transfer-instruments]] — 2023-modified, 2026-09-15-captured Marketplace LEM API/Customer Area guide separating user bank instruments from liable-account company payout accounts, verification state, stable update IDs and irreversible delete effects.


- [[source-adyen-docs-marketplaces-manage-legal-entities]] — 2024-modified, 2026-09-15-captured Marketplaces Legal Entity Management API v3 guide for create/view/update and main-entity type changes, with role, region, redaction and verification-rerun boundaries.


- [[source-adyen-docs-marketplaces-verification-requirements]] — 2023-modified, 2026-09-15-captured Marketplace user-verification guide for country, entity, minors and optional financial-product conditions, including base-integration versus product-check wording.


- [[source-adyen-docs-marketplaces-integration-checklist]] — 2023-modified, 2026-09-15-captured Marketplace-path Adyen for Platforms integration/go-live checklist for balance-platform resources, credentials, onboarding, split payments, payouts, reconciliation and separate live setup.


- [[source-adyen-docs-marketplaces-get-started]] — 2022-modified, 2026-09-15-captured Marketplace integration sequence from sales fit/design through test and separately configured live account.


- [[source-adyen-docs-marketplaces-kyc-verification-codes-sub-errors]] — 2023-modified, 2026-09-15-captured Marketplace-path KYC suberror catalog for Platforms/Issuing integrations, including the `1_5052` setup stop and sample-array wording conflict.


- [[source-adyen-docs-marketplaces-test-verification-errors]] — 2026-09-15 Marketplace-path TEST guide for forced legal-entity/document/transfer-instrument suberrors, owner account-holder checks and conditional remediation; hosted onboarding excluded.


- [[source-adyen-docs-marketplaces-verification-requirements-document-requirements]] — 2023-modified, 2026-09-15-captured Marketplaces-path conditional verification-document catalog; product/version and file/recency gates, with an unresolved photo-ID file-count mismatch.


- [[source-adyen-docs-marketplaces]] — 2026-09-15 Marketplaces route of Adyen for Platforms: branded online-only marketplace model, onboarding/verification, split payments, payout choices, dated region lists and optional financial products.


- [[source-adyen-docs-platforms-us-tax-forms]] — 2026-09-15 US direct-payout 1099-K filing-scope and platform retrieval/PDF-delivery guide with a 2025 AND-versus-OR threshold conflict and role gates; title also mentions 1099-NEC but body details only 1099-K, and instructions do not prove filing or delivery.


- [[source-adyen-docs-platforms-us-tax-forms-edelivery-consent]] — 2026-09-15 US direct-payout 1099-K electronic-only consent guide for platform UI, LEM check/set calls, withdrawal route, registration deadline and platform delivery/access responsibility; no proof of current tax law or form delivery.

- [[source-adyen-api-explorer-legalentity-latest-post-legalentities-id-settaxelectronicdeliveryconsent]] — 2026-11-03-captured Legal Entity Management API v4 TEST POST reference for setting a legal entity's US1099-K electronic-delivery consent boolean; request status is separate from tax-form delivery or legal-compliance proof.



- [[source-adyen-docs-platforms-transfer-transactions]] — 2026-09-15 balance-platform transaction tracking hub for transfer status meanings, webhook/API routes and failed/refused/returned handling; booked source debit is not bank receipt.


- [[source-adyen-docs-platforms-balance-updates-use-cases]] — 2026-09-15 pilot Balance webhook TEST examples for platform-wide, account-holder and per-balance-account thresholds; JPY 1,000 prose versus 100000 example value needs verification, and sample events do not show balanceAccountId.


- [[source-adyen-docs-platforms-top-up-balance-account]] — 2026-09-15 Platforms overview defining user/liable balance-account top-ups as incoming external transfers and routing scheduled, on-demand and webhook detail; initiation is not booked-credit proof.


- [[source-adyen-docs-platforms-payout-reconciliation]] — 2026-09-15 payout-reconciliation method and availability matrix across managed, custom scheduled, on-demand and cashout routes.


- [[source-adyen-docs-platforms-cash-out-instantly]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms CashOut guide covers early access to pending available funds with an optional instant payout to the user’s transfer instrument.


- [[source-adyen-docs-platforms-balance-updates-manage-balance-webhook]] — 2026-09-15-captured pilot Configuration API guide for viewing, PATCHing, deactivating and deleting Balance webhook settings; a PATCH must retain wanted conditions, and removing the last one broadens alerts to all target balance changes.


- [[source-adyen-docs-platforms-settle-funds]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms sales-day settlement guide explains how capture determines batch assignment and how sales-day close, settlement delay and bank holidays affect balance-account availability.


- [[source-adyen-docs-platforms-settle-funds-pass-through-settlement]] — 2025-modified, 2026-09-15-captured deprecated Platforms settlement guide for scheme/method-dependent batches, weekday timing, adjustment dates and payment-level reconciliation; no payout or bank-receipt proof.


- [[source-adyen-docs-platforms-quickstart-guide-payouts]] — 2026-09-15 Platforms quickstart for user balance-account settlement, verified-bank payout choices, fund-availability timing and missed-payout investigation; ETA and balance credit are not bank-receipt proof.


- [[source-adyen-docs-platforms-custom-payouts-configure-settlement-delay]] — 2026-09-15 Platforms Configuration API guide to per-balance-account settlement-delay override, approval and managed-schedule limits, and conditional sales-day closing-time preservation.


- [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts-view-custom-payout-executions]] — 2026-12-27 · Adyen for Platforms guide to viewing custom payout schedule executions in Customer Area and through the Configuration API and tracking resulting transfers.


- [[source-adyen-docs-platforms-balance-updates-configure-balance-webhook]] — 2026-09-15-captured pilot Balance webhook setup for platform, account-holder or balance-account targets, role and 20-by-20 limits, and conflicting all-versus-any condition wording; alert configuration is not funds-movement proof.

- [[source-adyen-docs-platforms-balance-updates]] — 2026-09-15 pilot Balance webhook overview for scoped balance-change notifications and platform-to-account-holder-to-account inheritance.



- [[source-adyen-docs-platforms-quickstart-guide-reporting]] — 2026-09-15 Platforms quickstart routing user-facing dashboard components, balance-account reports and payment-processing report reconciliation with BPPR/BPAR limitations.


- [[source-adyen-docs-platforms-managed-payouts-view-payout-executions]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers viewing managed payout schedule executions on a balance account and tracking resulting transfers.


- [[source-adyen-docs-platforms-top-up-balance-account-scheduled-top-ups]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers scheduled direct-debit top-ups through Configuration API pull sweeps on users' balance accounts.


- [[source-adyen-docs-platforms-transfer-transactions-track-api]] — 2026-09-15 Transfers API transaction-query guide for platform/account-holder/balance-account scope, internal/external signed rows, pending/booked dates and pagination; sample identifiers conflict and rows are not bank-receipt proof.


- [[source-adyen-docs-platforms-custom-payouts-on-demand-payouts-approve-cancel-payouts]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers Transfers API approval and cancellation of on-demand payouts pending additional review.


- [[source-adyen-docs-platforms-payout-amount]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide explains available-balance and current-balance payout limits for managed and custom payouts.


- [[source-adyen-docs-platforms-custom-payouts-transfer-routes]] — 2023-modified, 2026-09-15-captured Platforms Configuration API guide to calculate bank-payout route priorities and requirements by country or counterparty before a separate payout request.

- [[source-adyen-docs-marketplaces-custom-payouts-transfer-routes]] — 2023-modified, 2026-09-15-captured Marketplace-path Configuration API lookup for bank-payout route priorities and requirements by country or counterparty; calculation precedes separate payout execution.



- [[source-adyen-docs-platforms-top-up-balance-account-on-demand-top-ups]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers user-funded, on-demand balance account top-ups through Checkout POST /payments using a verified bank account or another payment method.


- [[source-adyen-docs-platforms-top-up-balance-account-top-up-webhooks]] — 2026-09-15 Platforms scheduled/on-demand top-up webhook guide for separate incoming credit and outgoing fee legs, status stages and booked-event matching; no external debit finality or bank-receipt proof.


- [[source-adyen-docs-platforms-cash-out-instantly-cashout-webhooks]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms cashout webhook guide covers balance-account transfers and tracking an optional payout to the user's transfer instrument.

- [[source-adyen-docs-platforms-cash-out-instantly-cashout-request]] — 2026-09-15-captured Platforms `/cashouts` request guide for pending-balance cashout with optional transfer-instrument payout, capability/route/fee checks, asynchronous outcome and failure reversal; request success is not bank-receipt proof.



- [[source-adyen-docs-platforms-payout-descriptions]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers payout descriptions for managed and custom schedules, on-demand transfers and Cashout.


- [[source-adyen-docs-platforms-managed-payouts-use-managed-payouts]] — 2026-12-27 · Adyen for Platforms guide to applying and managing managed payout schedules on users’ balance accounts through the Customer Area, Configuration API and eligible automatic application.


- [[source-adyen-docs-platforms-custom-payouts]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms custom payouts guide covers scheduled and on-demand transfers to users' verified bank accounts.


- [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers configuring and tracking custom scheduled payouts from balance accounts to users' verified bank accounts.


- [[source-adyen-docs-platforms-custom-payouts-on-demand-payouts]] — 2026-12-27 · Adyen for Platforms’ December 27, 2026 guide covers initiating on-demand user bank payouts through POST /transfers or Customer Area and tracking them through Customer Area or webhooks.


- [[source-adyen-docs-platforms-managed-payouts]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers managed payout schedules for local payouts from users' balance accounts.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-refunds]] — 2024-modified, 2026-09-15-captured POS referenced-refund method hub for explicit versus original split, partial-refund cap and child procedure routes; request choice is not outcome proof.


- [[source-adyen-docs-platforms-multi-pay-in]] — 2026-12-27 · The 2026-12-27 guide describes the Adyen for Platforms online multi pay-in pilot for consolidating third-party and Adyen-processed payments.


- [[source-adyen-docs-platforms-quickstart-guide-payments]] — 2026-09-15 Platforms payments quickstart for online/POS store-to-balance flow, payment-method routes, request-over-profile split precedence and settlement batches; no completed funds movement is shown.

- [[source-adyen-docs-platforms-settle-funds-configure-closing-time]] — 2026-09-15 Platforms balance-account sales-day closing-time configuration guide for local hourly 00:00–07:00 cutoffs, conditional business-day settlement delay and method-schedule exceptions; response/webhook is settings evidence, not payout proof.



- [[source-adyen-docs-platforms-multi-pay-in-receive-funds]] — 2026-09-15 guide to allowlisted partner bank payouts into an Adyen-held multi pay-in account and incoming credit webhooks; account credit precedes separate user allocation.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers request-level splits for in-person payment authorizations, captures and referenced refunds.


- [[source-adyen-docs-platforms-payment-methods-customer-area]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms Customer Area guide covers store payment-method requests and management, including currency changes through the Management API.


- [[source-adyen-docs-platforms-online-payments-split-transactions]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers API split instructions for specific online transactions between balance accounts.


- [[source-adyen-docs-platforms-in-person-payments-donations-in-person]] — 2026-09-15 Platforms in-person Giving implementation guide for user account-holder campaigns, distinct sale/donation transactions, terminal receipt lookup and donation-outcome webhook.


- [[source-adyen-docs-platforms-in-person-payments-payment-facilitators]] — 2026-09-15 Platforms Terminal API/standalone guide for payment-facilitator user data, store versus request routes and combined split encoding; no account or funds-movement proof.


- [[source-adyen-docs-platforms-in-person-payments-tipping]] — 2023-modified, 2026-09-15-captured Terminal API guide to whole-tip user-balance booking through a Tip split item, with liable default, receipt/standalone limits and illustrative payload inconsistencies.


- [[source-adyen-docs-platforms-quickstart-guide-terminals]] — 2026-09-15 Platforms terminal-offering quickstart for software/hardware, architecture, logistics, onboarding, store assignment, fleet service and cost reconciliation; recommendations do not prove live configuration or payments.


- [[source-adyen-docs-platforms-online-payments-payment-facilitators]] — 2026-09-15 online Checkout facilitator guide for scheme-required sub-merchant data, scoped user Merchant-of-Record wording, pre-live IDs and shopper descriptors; examples do not prove eligibility or funds flow.


- [[source-adyen-docs-platforms-in-person-payments-surcharge]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers in-person surcharge methods, regional restrictions and balance-account reconciliation.


- [[source-adyen-docs-platforms-in-person-payments-surcharge-configuration]] — 2026-09-15 Platforms in-person Management API configuration-based surcharge guide, with rule and device limits plus Terminal API instructions to book the calculated amount to one user balance account.


- [[source-adyen-docs-platforms-in-person-payments-surcharge-dynamic]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide explains how to submit a dynamic in-person surcharge through Terminal API and direct it to one of the platform user's balance accounts.


- [[source-adyen-docs-platforms-automatic-split-configuration]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide explains automatic split configuration for transactions processed through users’ stores and how Adyen selects applicable split instructions.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-refunds-refund-original-split]] — 2024-modified, 2026-09-15-captured referenced Terminal API full-refund example inheriting original request splits, with asynchronous outcome and inconsistent fee/amount samples.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-refunds-refund-split-instructions]] — 2024-modified, 2026-09-15-captured Terminal API referenced-refund split guide for partial/full reversal fields, original split references and asynchronous outcome; response is not refund completion.


- [[source-adyen-docs-platforms-online-payments-transaction-fees]] — 2023-modified, 2026-09-15-captured online/POS platform fee split hierarchy, liable-account default and transfer/report reconciliation; worked examples contain account-destination and currency contradictions.


- [[source-adyen-docs-platforms-multi-pay-in-top-up-multi-pay-in]] — 2026-09-15 multi pay-in internal top-up guide from platform liable balance account to multi pay-in account, with Transfers API request fields and two-sided booked-event tracking; not a bank deposit or user allocation proof.


- [[source-adyen-docs-platforms-in-person-payments-transaction-fees]] — 2023-modified, 2026-09-15-captured Terminal API fee-allocation guide for aggregate/granular split precedence, liable-account default and report/webhook tracking; illustrative fee-account payloads conflict.


- [[source-adyen-docs-platforms-payment-methods-api]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Management API guide covers requesting and maintaining payment methods for users’ stores under a merchant account.

- [[source-adyen-docs-platforms-payment-methods]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms catalog covers per-store ecommerce and POS payment method types, including separate MB WAY (mbway) and MB WAY POS (mbway_pos) entries.


- [[source-adyen-docs-platforms-online-payments-donations-online]] — 2026-09-15 Platforms API-only Giving route for user-store donation campaigns, original-payment token and separate nonprofit donation transaction with DONATION-webhook outcome.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-payments-at-capture]] — 2023-modified, 2026-09-15-captured Terminal API delayed/separate-capture split guide, including amount-change and invalid-balance liable-account fallbacks, unsupported split types and webhook stages.


- [[source-adyen-docs-platforms-online-payments-checkout-components]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers building a web checkout with Web Components and the Sessions flow.


- [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-payments-at-authorization]] — 2023-modified, 2026-09-15-captured Terminal API per-payment split-format/units guide, standalone exclusion, fee fallback and invalid-target liable booking; webhooks distinguish booking states.


- [[source-adyen-docs-platforms-online-payments-surcharge]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers API-only online surcharges for new card details and stored-card one-click payments.


- [[source-adyen-docs-platforms-online-payments-split-transactions-split-payments-at-authorization]] — 2026-09-15 Platforms online authorization-time split guide for user/liable balance accounts, capability and destination fall-backs, per-split webhooks and capture-time override; instructions are not booking or payout proof.


- [[source-adyen-docs-platforms-multi-pay-in-refunds]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers third-party multi pay-in refunds through Checkout API and the pilot rules for omitted splits.


- [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers creating automatic split configuration profiles and linking them to users’ stores and balance accounts.


- [[source-adyen-docs-platforms-online-payments-split-transactions-split-refunds]] — 2026-09-15 Platforms Checkout refund split-booking guide covering explicit debits, authorization-ratio fallback, liable-account fallback and asynchronous refund/transfer evidence.

- [[source-adyen-docs-marketplaces-split-transactions-split-refunds]] — 2026-09-15 Marketplace-path Checkout split-refund guide for explicit user/liable deductions, full-refund authorization-ratio and invalid-target liable fallbacks, and asynchronous per-split booking evidence; examples have a fee transfer-ID mismatch, fee/commission account mismatches and a repeated booked transaction ID.



- [[source-adyen-docs-platforms-multi-pay-in-payments]] — 2026-12-27 · Adyen’s 2026-12-27 multi pay-in guide explains how platforms allocate and reconcile individual payments processed by third-party pay-in partners.


- [[source-adyen-docs-platforms-online-payments-split-transactions-split-payments-at-capture]] — 2023-modified, 2026-09-15-captured Platforms guide to capture-time online-payment split override, partial-capture rules, liable-account fallback and per-split webhook tracking; test examples do not prove booked funds.


- [[source-adyen-docs-platforms-online-payments-split-transactions-split-chargebacks]] — 2023-modified, 2026-09-15-captured online-platform chargeback booking guide for liable/user/ratio allocation, payment-versus-capture precedence, target-account fallback and split-grain movement events.


- [[source-adyen-docs-platforms-in-person-payments]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers in-person payment splits for Terminal API integrations and standalone payments.


- [[source-adyen-docs-platforms-online-payments]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms online payments guide explains how Adyen selects split instructions for transactions processed on behalf of users.


- [[source-adyen-docs-platforms-process-payments]] — 2023-modified, 2026-09-15-captured Platforms online/POS processing overview with request-over-profile split precedence, liable-account default and illustrative balance-account/payout flow; examples are not financial proof.


- [[source-adyen-docs-platforms-financial-products]] — 2023-modified, 2026-09-15-captured platform product hub orienting business accounts, Capital, Issuing and Payouts; product-specific eligibility and activation belong to their guides.


- [[source-adyen-docs-platforms-verification-requirements-reference-additional-products-brand-specific-industry-codes]] — 2026-09-15 brand-specific IC/MCC classification and conditional approval-contact guide for Platforms business accounts; the pinned export has no accepted-code list or eligibility proof.


- [[source-adyen-docs-platforms-verification-requirements-reference-additional-products-industry-codes]] — 2026-09-15 Platforms IC/MCC selection and approval-contact reference; captured code table is absent and does not prove industry or business-account eligibility.


- [[source-adyen-docs-platforms-onboard-users-onboarding-steps]] — 2026-09-15 onboarding-step filter export with hosted/on-invite/v4 selected but Location and entity-type filters missing; no concrete step result is present.


- [[source-adyen-docs-platforms-account-structure-resources-legal-entity-management]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Legal Entity Management guide covers user verification resources and how business lines affect store payment method eligibility.


- [[source-adyen-docs-platforms-manage-access]] — 2023-modified, 2026-09-15-captured Platforms Customer Area/team-access overview for admin email activation, role-assigned users and separate payments/balance/financial-product credential routes; no operation-level permission proof.


- [[source-adyen-docs-platforms-manage-reserve-account]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide explains how to monitor and fund the platform’s reserve account for transfers that leave users’ balances negative.


- [[source-adyen-docs-platforms-manage-liable-accounts]] — 2026-09-15 guide to platform-owned main, incorrect-splits and compensation liable balances, including conditional negative-balance handling; not account-specific fund or bank-receipt proof.


- [[source-adyen-docs-platforms-kyc-verification-codes]] — 2021-modified, 2026-09-15-captured Platforms/Issuing verification-code taxonomy and account-holder capability problems retrieval route; actions are conditional suggestions, not verification outcomes.

- [[source-adyen-docs-platforms-test-verification-errors]] — 2026-09-15 Platforms/Issuing test-only Legal Entity Management API guide to forcing verification suberrors and simulating remediation; examples do not prove live verification.



- [[source-adyen-docs-platforms-quickstart-guide-customer-area]] — 2026-09-15 Platforms Customer Area quickstart for operational views, company/merchant-account access and user-role hygiene; UI visibility does not prove financial outcomes.


- [[source-adyen-docs-platforms-manage-access-webservice-roles]] — 2023-modified, 2026-09-15-captured Balance Platform API credential role catalog for configuration, optional Issuing, and Transfers API permissions, including BCL PCI sensitivity and v1-only transfer-initiation role; no actual grant or operation proof.


- [[source-adyen-docs-platforms-verification-overview-verification-types]] — 2026-09-15 Platforms guide comparing upfront verification with payment-facilitator-only staggered verification, tier-change payout conditions and country-specific tier currencies.


- [[source-adyen-docs-platforms-account-structure-resources-financial-products]] — 2026-09-15 Platforms example separating regional platform accounts, liable/grant resources and user account holders, balance accounts, payment instruments, transfer instruments, legal entities and business lines; examples do not prove product grants or money movement.


- [[source-adyen-docs-platforms-account-structure-resources-platform-structure]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide illustrates payment-facilitator account structure and the path from an in-person payment to user payout.


- [[source-adyen-docs-platforms-account-structure-resources]] — 2021-modified, 2026-09-15-captured current Platforms account-resource map for company/merchant/store, region-specific balance platforms, user account-holder/balance/legal-entity links and platform liable resources; it does not prove account or fund state.


- [[source-adyen-docs-platforms-quickstart-guide]] — 2026-09-15 Platforms quickstart orienting Adyen team roles, account/balance/legal-entity resources and next-step guides; not operational or financial-outcome proof.


- [[source-adyen-docs-platforms-account-holder-status]] — 2026-09-15 Platforms guide to active/suspended/closed account-holder state, Adyen-initiated inheritance and post-settlement split routing by pay-in capability; status guidance is not verification, settlement or payout proof.


- [[source-adyen-docs-platforms-verification-requirements-upload-bank-document]] — 2026-09-15 limited-availability Hosted Onboarding bank-document upload/feedback guide with name, file and manual-review conditions; upload acceptance is not verification approval.


- [[source-adyen-docs-platforms-manage-account-holder-risk]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms Score guide covers Customer Area account-holder risk reviews and the reasons required for suspension or closure.


- [[source-adyen-docs-platforms-identify-account-holder-risk]] — 2026-09-15 Score overview for platform-user risk signals, weighted scores, linked-account grouping, platform-selected controls and limited device-data pilot.


- [[source-adyen-docs-platforms-manage-balance-accounts]] — 2026-09-15 Configuration API/Customer Area guide to account-holder-linked balance-account creation, viewing, description update and permanent zero-balance closure; examples do not prove funded state or payout.

- [[source-adyen-docs-platforms-balance-types]] — 2026-09-15 Platforms per-currency balance-type definitions, viewing routes and examples, including an unresolved Available and Pending available formula-versus-example conflicts.



- [[source-adyen-docs-platforms-manage-access-api-credentials-web-service]] — 2023-modified, 2026-09-15-captured balance-platform web service/LEM credential, role, test/live, rotation and deactivation guide; possession does not prove permission or operation.


- [[source-adyen-docs-platforms-onboard-users]] — 2024-modified, 2026-09-15-captured Platforms hosted/invite/API-only onboarding overview, with entity/country and capability gates; data collection is not verification approval.


- [[source-adyen-docs-platforms-onboard-users-onboarding-versions]] — dated onboarding-version overview and v2-to-v4 Hosted/API-only migration conditions; its v4 stable statement conflicts with a later v3 stable reference.


- [[source-adyen-docs-platforms-verification-requirements-reference-additional-products]] — 2023-modified, 2026-09-15-captured Platforms additional-capabilities data reference for conditional financial-account FATCA/CRS, business-account industry codes and business-account/issuing source of funds; no eligibility or enabled-capability proof.


- [[source-adyen-docs-platforms-kyc-verification-codes-general-verification-errors]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms and Adyen Issuing reference maps general KYC verification errors to possible suberrors or remediating action codes.


- [[source-adyen-docs-platforms-quickstart-guide-support]] — 2026-09-15 Platforms support quickstart assigning user-facing support to the platform and Adyen escalation to its business, with KYC/payout troubleshooting and ticket routes; examples and typical timing are not response or financial-outcome guarantees.


- [[source-adyen-docs-platforms-kyc-insights]] — 2026-09-15 Customer Area balance-platform KYC analytics guide for dated onboarding cohorts, verification metrics and historical errors; aggregate trends are not individual current-eligibility proof.


- [[source-adyen-docs-platforms-verification-overview]] — 2023-modified, 2026-09-15-captured Platforms verification overview for capability requests, data-change/review checks, version-qualified deadlines and asynchronous status; a deadline or request is not capability approval.


- [[source-adyen-docs-platforms-verification-overview-data-review-process]] — 2023-modified, 2026-09-15-captured periodic user-data review process: webhook/deadline, optional v3/v4 proactive request, hosted/API-only confirmation, and subsequent valid/invalid verification results; no account-specific outcome proof.


- [[source-adyen-docs-platforms-verification-overview-capabilities]] — 2024-modified, 2026-09-15-captured account-holder capability guide for requested/allowed/enabled settings, verification statuses, product-specific capability tables and deadline exceptions.


- [[source-adyen-docs-platforms-onboard-users-pci-forms]] — 2026-09-15 Platforms guide to sales-channel-dependent user SAQs, hosted/custom-UI signing and Legal Entity Management API document/status routes; submission is not independent PCI or capability approval.


- [[source-adyen-docs-platforms-onboard-users-customize-hosted-onboarding]] — 2024-modified, 2026-09-15-captured Platforms/Issuing hosted-onboarding theme, link-setting, test and debug guide; UI controls do not establish verification approval.


- [[source-adyen-docs-platforms-quickstart-guide-onboarding-and-kyc]] — 2026-09-15 Platforms user-onboarding/KYC quickstart for hosted and API-only methods, conditional verification, Terms/PCI and support; guidance does not prove capability activation or payout.


- [[source-adyen-docs-platforms-onboard-users-terms-of-service]] — 2026-09-15 Adyen for Platforms Terms guide for main-entity document generation, individual or authorized-signatory acceptance, test/live type differences and acceptance-info retrieval; examples do not prove actual legal consent or capability enablement.


- [[source-adyen-docs-platforms-kyc-verification-codes-remediating-actions]] — 2021-modified, 2026-09-15-captured Platforms/Issuing verification remediation-code catalog with parent/suberror placement, object-specific messages, conditional missing-data codes and duplicated `2_198` wording.


- [[source-adyen-docs-platforms-onboard-users-components]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Onboarding components overview points to the Transfer Instrument component for adding and verifying bank accounts in the platform UI.


- [[source-adyen-docs-platforms-manage-stores]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers store management through the Customer Area and Management API, including precautions for closing POS stores with terminals.


- [[source-adyen-docs-platforms-verification-requirements-onboarding-guidelines]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms onboarding guidelines cover general user verification and direct readers to selected country guides.


- [[source-adyen-docs-platforms-manage-transfer-instruments]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers transfer instrument management through the Legal Entity Management API and Customer Area viewing of users’ instruments and management of company payout accounts.


- [[source-adyen-docs-platforms-verification-requirements-document-requirements]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers verification document uploads for API-only and hosted onboarding, including product-specific requirements.


- [[source-adyen-docs-platforms-manage-account-holders]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers managing platform account holders through the Configuration API and Customer Area.


- [[source-adyen-docs-platforms-manage-legal-entities]] — 2024-modified, 2026-09-15-captured Adyen for Platforms Legal Entity Management API v3 guide for creating, viewing and updating legal entities, with role, region and verification-rerun boundaries.


- [[source-adyen-docs-platforms-verification-requirements]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms and Issuing verification guide covers user information requirements by country, entity type and product, including US custom onboarding disclosures.


- [[source-adyen-docs-platforms-onboard-users-onboarding-versions-onboarding-v4]] — 2026-12-27 · The December 27, 2026 Adyen Platforms onboarding v4 guide covers hosted and API-only validation and the onboarding options for unincorporated partnerships.


- [[source-adyen-docs-platforms-verification-requirements-data-formats-per-country]] — 2024-modified, 2026-09-15-captured country/entity data-format reference for Adyen for Platforms and issuing, with onboarding-version and document-verification exceptions.

- [[source-adyen-docs-marketplaces-verification-requirements-data-formats-per-country]] — 2023-modified, 2026-09-15-captured Marketplace-path country/entity data-format reference for Platforms or issuing integrations; country/field-specific separator rules, onboarding-version qualifiers and document-verification exceptions.



- [[source-adyen-docs-platforms-get-started]] — 2022-modified, 2026-09-15-captured Platforms onboarding overview from Adyen contact/design through test integration, live application and separately replicated live setup; no activation or money-movement proof.


- [[source-adyen-docs-platforms-integration-checklist]] — 2023-modified, 2026-09-15-captured Adyen for Platforms resource, API, onboarding, splits, payout, reporting and go-live checklist; test examples and steps do not prove verified capabilities or financial outcomes.


- [[source-adyen-docs-platforms]] — 2026-09-15 current Adyen for Platforms landing page for platform/user model, verification, split-payments and payout routes, regional lists and separate optional financial products.

- [[source-adyen-docs-platforms-payout-webhooks]] — 2026-09-15 Platforms Transfer webhook guide distinguishing payout request, balance booking, bank tracking/credit, failure and return states.

- [[source-adyen-docs-platforms-view-transfers-details]] — 2026-09-15 Platforms Customer Area/Transfers API guide for listing and inspecting payment, bank and internal transfer records, with status and example limits.

- [[source-adyen-docs-platforms-transfer-transactions-track-webhooks]] — 2026-09-15 Transaction webhook guide for balance-account debit/credit events across external and internal transfers, distinct from Transfer webhook status changes.



- [[source-adyen-docs-platforms-view-payout-transfers-details]] — 2026-09-15 Platforms Customer Area and Transfers API list/detail guide with role-gated confirmation letters that prove instruction sent, not beneficiary-bank receipt.



## Related

- [[adyen-payments]] — general channel orientation.
- [[adyen-mirakl]] — connector using Adyen for Platforms; distinct from the platform overview.
- [[adyen-reporting]] — reporting route.
- [[adyen]] — provider profile.

---
title: "Adyen Business Accounts"
type: concept
category: technology
tags: [adyen, business-accounts, platforms, financial-products]
---

## Definition

Adyen Business accounts are a separate Adyen for Platforms financial product for eligible platform users' business-related incoming/outgoing third-party transfers and direct receipt of platform payouts into an Adyen account. The 2023-modified overview describes API or Hosted Onboarding integration and calls the feature in development. These are dated product descriptions, not evidence that a specific user has an opened account or that any transfer settled. [[source-adyen-docs-business-accounts]]

## Evidence boundary

The captured overview conditions eligibility on user entity type, supported operating region, associated UBO/individual residence wording, and additional verification information. It lists US, mainland UK and Eurozone contexts with exclusions and US-specific onboarding detail, but those dated descriptions do not establish current regional availability, account approval, legal ownership, live balance, transfer completion or bank receipt. Keep Business accounts distinct from Capital grants and external-bank payouts; use child guides for verification, roles, consent and lifecycle.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Transfer initiation.** The September 15 guide referred to users in the EEA and directed platforms to an authorised response header. December 27 explicitly includes the UK. In this SCA initiation flow, HTTP 2XX confirms authentication and Adyen’s receipt of the transfer request. Transfer authorization requires separate confirmation. Look for the `balancePlatform.transfer.updated` webhook with status `authorised`. The reviewer approval flow has its own header and webhook checks. [[source-adyen-docs-business-accounts-sca-for-funds-transfers]]
>
> **Device association.** September’s removal-before-retry remedy for an existing link belongs to the deprecated flow. The recommended December flow replaces the existing link automatically. Submit the first `POST /scaDevices/{deviceId}/scaAssociations` within three minutes of registration. Later associations are exempt from this deadline. [[source-adyen-docs-business-accounts-manage-sca-devices]]
>
> **Limit precedence.** The balance-account guide describes matching account limits overriding platform limits but also describes an unset platform limit applying. This inconsistency persists in both captures. Check the effective limit before assuming an override or a fallback. [[source-adyen-docs-business-accounts-use-transfer-limits-balance-accounts]]
>
> **Transfer timing.** Both versions give 16:30 CET in the SEPA Wire example and 16:55 CET in the table. Verify the cutoff for the route. Processing and settlement estimates do not guarantee when the beneficiary will receive funds. [[source-adyen-docs-business-accounts-send-funds]]

> [!warning] Contradiction
> **AdyenPremium.** In the December 27 guide, a platform can share returns with users in the EU and US. In the UK only the platform receives returns. If a business account earns returns and closes before month-end, Adyen redirects the user share to the holder’s oldest active business account in the same currency. Only when none qualifies does Adyen settle that share in the platform’s liable balance account. The wiki flags a discrepancy in the redirected booking example. The text names the liable account while the test payload describes a user’s balance account. Check `data.balanceAccount.id` in the `balancePlatform.transfer.updated` webhook with `data.status` set to `booked` to identify the credited account. [[source-adyen-docs-business-accounts-earn-returns]]

## Sources

- [[source-adyen-docs-business-accounts-earn-returns]] — 2026-12-27 · This guide explains how Adyen calculates and settles AdyenPremium returns on business account balances in the EU, US and UK and how you can use transfer webhooks to reconcile settlements.

- [[source-adyen-api-explorer-open-banking-latest-get-accountverification-reports-code]] — 2026-11-07-captured Open Banking Gateway v1 Test/Live report GET by callback code for an external individual's bank-account details; report readback is not Business Account opening or payment proof, and its ACH example repeats one account ID across distinct accounts.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id-transferlimits]] — 2026-11-03-captured Balance Platform API v2 TEST GET reference for filtered balance-platform transfer-limit readback, including status, scope, amount and SCA state; listing does not approve a limit or prove a funds-transfer outcome.

> [!warning] Contradiction
> The API reference requires `transferLimits` and shows that key (assigned raw lines 29–35, 88–131), while the linked Business Accounts balance-platform guide's same-route example shows `transfer` (guide raw lines 119–123, 154–197). Verify the actual response contract before client parsing.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceplatforms-id-transferlimits]] — 2026-11-03-captured Balance Platform API v2 TEST POST to create a platform transfer-limit configuration by platform ID, with amount/scope/type, optional SCA timing and scheduled or pending status; `200` is not transfer or SCA-completion proof.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-registereddevices-deviceid-associations]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH to complete registered-SCA-device association with up to five payment-instrument IDs using authentication SDK output; association is not a later SCA or transfer outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-post-registereddevices-deviceid-associations]] — 2026-11-03-captured Balance Platform API v2 TEST POST initiating association of a registered SCA device with up to five payment-instrument IDs; optional SDK input continues the flow, so 200 is not completed association or authentication.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-registereddevices-id]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH reference for finalizing SCA-device registration with a prior POST device ID, payment-instrument ID and SDK output; its optional `success` description says initiation despite the completion heading, while the Business Accounts guide checks for `success: true`.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceplatforms-id-transferlimits-transferlimitid]] — 2026-11-03-captured Balance Platform API v2 TEST delete reference for a pending or scheduled platform-level transfer limit by platform and limit IDs; active limits cannot be deleted, and 204 is not a transfer outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id-transferlimits-transferlimitid]] — 2026-11-03-captured Balance Platform API v2 TEST GET for one platform transfer limit, its scope, amount, timing and SCA/limit statuses; readback is not enforcement, SCA completion or transfer proof.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceaccounts-id-transferlimits-transferlimitid]] — 2026-11-03-captured Balance Platform API v2 TEST DELETE for a scheduled or pending balance-account transfer limit by two path IDs; active limits are excluded and bodyless 204 does not establish funds movement.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transferlimits-transferlimitid]] — 2026-11-03-captured Balance Platform API v2 TEST readback of one balance-account transfer limit, including amount, scope, status and SCA state; readback does not prove transfer execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transferlimits]] — 2026-11-03-captured Balance Platform API v2 TEST GET for configured balance-account transfer limits, with optional filters, amount units and distinct limit/SCA statuses; readback does not prove transfer approval or funds delivery.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transferlimits-current]] — 2026-11-03-captured Balance Platform API v2 TEST GET for balance-account transfer-limit readback by optional transfer type and scope; returned limit/SCA state is not a transfer outcome.

> [!warning] Contradiction
> The source describes limits that currently apply, while its response status enum also allows inactive, pending-SCA and scheduled values. It does not say whether such rows appear on this `current` route. [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-transferlimits-current]]


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-id-transferlimits]] — 2026-11-03-captured Balance Platform API v2 TEST reference for creating a balance-account transfer limit, including scope/type, SCA initiation choice and returned pending/scheduled/active/inactive states; creation is not transfer execution or bank receipt.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-id-transferlimits-approve]] — 2026-11-03-captured Balance Platform API v2 TEST POST for approving pending SCA transfer limits on a balance account by submitted limit IDs; 204 has no returned state and does not prove limit enforcement or a funds-transfer outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-post-scadevices-deviceid-scaassociations]] — 2026-11-03-captured Balance Platform API v2 TEST POST for associating an SCA device with account-holder, legal-entity or payment-instrument IDs; creation can return pending approval, while conditional single-device replacement activates the new association and removes the old one.


- [[source-adyen-api-explorer-balanceplatform-latest-post-mandates-mandateid-cancel]] — 2026-11-03-captured Balance Platform API v2 TEST POST to request direct-debit mandate cancellation by mandate ID; 202 means accepted, with no completion status or funds outcome documented.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-mandates-mandateid]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH for a direct debit mandate's optional linked payment-instrument ID; 202 accepts the amendment request without confirming changed mandate state or a collected debit.


- [[source-adyen-api-explorer-balanceplatform-latest-get-mandates-mandateid]] — 2026-11-03-captured Balance Platform API v2 TEST readback for one direct debit mandate by ID, including optional linked account/instrument IDs and reported status; the read does not change the mandate or prove a debit outcome.


- [[source-adyen-api-explorer-open-banking-latest-post-accountverification-routes]] — 2026-09-15-captured Open Banking Gateway v1 provider-route creation for external individuals' bank-account verification; returned links are flow entry, while connection, report and verification are separate later stages.


- [[source-adyen-api-explorer-open-banking-latest-overview]] — 2026-09-15-captured Open Banking API v1 catalog for AISP account-verification route creation and code-based report retrieval, with API key and EXTERNAL role; external individual verification is distinct from Business Account opening.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-payments-details]] — 2026-09-15-captured A2A Issuer API v1 open-payment detail retrieval with required user display and confirm/cancel token; HTTP 200 is a read result, not SCA, payment confirmation or settlement.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-payments-cancel]] — 2026-09-15-captured A2A Issuer API v1 cancellation request and redirect-link response for Business Account payments; the related iDEAL guide conditions cancellation completion on opening the returned cancel link.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-payments-confirm]] — 2026-09-15-captured A2A Issuer API v1 `POST /payments/confirm` two-call SCA flow for a balance account and payment token, with optional header-table and success/cancel link branches; request/redirect response is separate from settlement or bank receipt.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-ideal-profile-register]] — 2026-09-15-captured A2A Issuer API v1 iDEAL profile-registration request for an account holder and payment instruments; 200 returns a possible short-lived redirect, while the user must continue registration and no payment outcome is established.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-ideal-profile-authenticate]] — 2026-09-15-captured A2A Issuer API v1 iDEAL profile-authentication reference requiring prior user MFA, account-holder ID and iDEAL payload; the short-lived redirect URL initiates user completion, not a payment result.


- [[source-adyen-api-explorer-a2aissuer-api-latest-post-ideal-profile-auth-link]] — 2026-09-15-captured A2A Issuer API v1 route for a short-lived management link to an already registered account-holder iDEAL profile; link creation is separate from authentication and payment outcomes.


- [[source-adyen-api-explorer-a2aissuer-api-latest-overview]] — 2026-09-15-captured A2A payments API v1 issuer catalog for Business-account users, listing iDEAL profile and payment detail, SCA confirm and pending-cancel routes with API-key/issuer-role requirements; route listing is not payment completion proof.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-paymentinstrument-updated]] — 2026-09-15-captured payment-instrument-updated webhook reference also covering `bankAccount` instruments; optional branch details and a resource update do not prove account funding or transfer completion.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-mandate-updated]] — Balance-platform webhook reference for UK-linked direct-debit mandate updates, with optional mandate IDs/status (`pending`, `approved`, `cancelled`) and `bacs` type (captured 2026-09-15).


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-mandate-created]] — 2026-09-15-captured UK direct-debit mandate-created webhook reference; optional account/instrument IDs, bacs type and status field, separate from mandate approval or funds collection.


- [[source-adyen-api-explorer-transfers-latest-get-transactions]] — 2026-09-15-captured Transfers API v4 test-server transaction-list reference with required date bounds and account/platform scope, conditional cursor links, and separate transaction/transfer IDs; booked means balance-account booking, not beneficiary receipt. The endpoint also spans non-Business-Accounts platform contexts.


- [[source-adyen-api-explorer-balanceplatform-latest-post-registereddevices]] — 2026-09-15-captured Balance Platform API v2 TEST reference for initiating eligible SCA-device registration by payment instrument and SDK output; its 200 response requires SDK continuation and does not prove completed registration.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstruments]] — 2026-09-15-captured Balance Platform API v2 TEST `POST /paymentInstruments` contract for `bankAccount` business-account creation linked to a balance account, including NL/US/UK physical defaults and DE/FR virtual-local-IBAN description; response is not account funding or transfer proof.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-scaassociations]] — 2026-09-15-captured Balance Platform API v2 TEST `DELETE /scaAssociations` reference for removing specified SCA device associations from an account holder, legal entity or payment instrument; 204 documents association deletion, not device deregistration or a financial outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-mandates]] — 2026-09-15-captured Balance Platform API v2 test-server `GET /mandates` list reference for Business Account direct debit mandate records, optional linked-account/instrument filters and cursor pagination; a read does not approve mandates or collect funds.


- [[source-adyen-docs-business-accounts-verification-requirements-reference-additional-products-brand-specific-industry-codes]] — 2026-09-15-captured Business Accounts brand-specific IC/MCC classification and conditional approval-contact reference; the captured page omits its promised accepted-value list.


- [[source-adyen-docs-business-accounts-verification-requirements-reference-additional-products-industry-codes]] — 2026-09-15-captured Business Accounts IC/MCC selection and prior-approval reference; the captured page lacks its promised accepted-code list and leaves footnotes unanchored.


- [[source-adyen-docs-business-accounts-piisp]] — 2026-09-15 third-party PIISP Open Banking funds-confirmation guide for a consented Business Account holder; the amount-specific boolean is not a funds reservation, payment instruction or settlement proof.


- [[source-adyen-docs-business-accounts-compliance-guidelines-keeping-records]] — 2024-modified, 2026-09-15-captured Business Accounts service-record guide with at-least-five-year retention after offering termination, example categories and UK/Ireland-only vulnerability recording; not legal advice or retention/delivery proof.


- [[source-adyen-docs-business-accounts-implement-sca]] — 2022-modified, 2026-09-15-captured Business Accounts SCA overview of selected actions, Authentication SDK/device route and unresolved EEA-or-UK opening versus EEA-only install callout.


- [[source-adyen-docs-business-accounts-install-auth-sdk]] — 2026-12-27 · Adyen Business Accounts installation guide for the client-side Authentication SDK on native Android, native iOS and JavaScript web applications.


- [[source-adyen-docs-business-accounts-compliance-guidelines-reporting-to-adyen]] — 2024-modified, 2026-09-15-captured Business Accounts event notification, daily Accounts/Issuing fraud and quarterly complaints guidance, with UK/Ireland vulnerable-user totals; not legal advice or proof of reporting.


- [[source-adyen-docs-business-accounts-compliance-guidelines-eu-depositor-info-sheet]] — 2026-09-15 Adyen N.V. EU depositor sheet on Dutch guarantee limits, aggregation, exceptions, joint-group treatment and dated euro reimbursement; it does not establish coverage or payment for a specific account.


- [[source-adyen-docs-business-accounts-compliance-guidelines]] — 2022-10-26-modified, 2026-09-15-captured Business Accounts compliance-guidelines overview linking UI, communication, support, complaints, pricing, reporting and record topics, with conditional material pre-approval and France requirements; expressly not legal advice.


- [[source-adyen-docs-business-accounts-pisp]] — 2026-09-15 open-banking PISP guide for third-party payment initiation, separate payment-status and SCA-authorization lookups; consent, finalised SCA and submitted payment do not establish creditor settlement.


- [[source-adyen-docs-business-accounts-consent]] — 2026-09-15 TPP guide to Business Accounts Open Banking consent status, separate SCA authorization status, scoped/expiring access and revocation; TPP DELETE wording conflicts with the listed termination/revocation status labels.


- [[source-adyen-docs-business-accounts-compliance-guidelines-french-intermediary]] — 2026-09-15 France-qualified Business Accounts ORIAS intermediary-registration guideline for France-registered platforms serving French users, with director capacity, mandate, approval-dependent disclaimer and annual renewal; opening Capital wording conflicts with the Business Accounts body, and this is not legal advice or registration proof.


- [[source-adyen-docs-business-accounts-use-transfer-limits]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers outgoing external-bank transfer limits at balance-platform and individual balance-account levels.


- [[source-adyen-docs-business-accounts-compliance-guidelines-customer-complaints]] — 2024-modified, 2026-09-15-captured Business Accounts path for Adyen's financial-products complaints guideline, including identification, escalation and UK/Ireland additions; body mirrors the Platforms path and expressly is not legal advice.


- [[source-adyen-docs-business-accounts-accept-direct-debits-uk]] — 2019-modified, 2026-09-15-captured limited-availability UK Bacs direct-debit and mandate guide for Business Accounts, covering capability/account/balance checks and externally confirmed mandate changes; distinct from the SEPA route.


- [[source-adyen-docs-business-accounts-compliance-guidelines-pricing-and-eligibility]] — 2024-modified, 2026-09-15-captured pricing/eligibility compliance guide with Business Accounts/Issuing, EU/US/UK and UK-questionnaire scopes; Capital opening-copy mismatch and no-legal-advice boundary.


- [[source-adyen-docs-business-accounts-open-banking]] — 2026-09-15-captured TPP open-banking overview for Business Account information, payment initiation and funds checks, with licensing/QWAC onboarding and holder-consent boundary; its EU-only prose conflicts with UK API/availability rows.


- [[source-adyen-docs-business-accounts-use-transfer-limits-balance-platform]] — 2026-09-15 Business Accounts Configuration API guide for platform-wide outgoing-external transfer limits, condition/date lifecycle, readback and deletion/override; setup examples do not prove live enforcement or fund delivery.


- [[source-adyen-docs-business-accounts-compliance-guidelines-customer-service-support]] — 2024-modified, 2026-09-15-captured first/second-line support guide with critical-query intake, qualified retention trigger and UK/Ireland vulnerable-customer measures; not legal advice or proof of actual service performance.


- [[source-adyen-docs-business-accounts-receive-funds]] — 2022-modified, 2026-09-15-captured third-party incoming-credit and separate SEPA direct-debit guide, requiring receiveFromThirdParty allowed and enabled; priority/account-detail tables contain dated and inconsistent labels.


- [[source-adyen-docs-business-accounts-aisp]] — 2026-09-15 third-party AISP guide to consented Business Account information reads (accounts, balances and transactions), with account-list shape and transaction-path example mismatches; access is not payment initiation or bank receipt.


- [[source-adyen-docs-business-accounts-transactions-transaction-webhooks]] — 2026-09-15 transaction-webhook guide for booked balance-account debit/credit events across external/internal transfers, with broader Platforms/Issuing/Payouts prerequisite scope and unresolved example amount/account-role conflicts.


- [[source-adyen-docs-business-accounts-how-sca-works]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide outlines Authentication SDK challenges for API procedures requiring SCA in the EEA and UK.


- [[source-adyen-docs-business-accounts-view-available-limits]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide explains how platforms can check available outgoing transfer amount and count limits for a user’s balance account.


- [[source-adyen-docs-business-accounts-compliance-guidelines-marketing-user-communication]] — 2026-12-27 · Adyen’s December 27, 2026 Business Accounts marketing and user communication guide covers platform collateral review and EU, UK and US disclosures.


- [[source-adyen-docs-business-accounts-compliance-guidelines-user-interface]] — 2026-12-27 · Adyen’s 2026-12-27 Business Accounts interface compliance guide also covers US disclosure placement for non-hosted onboarding across all financial products.


- [[source-adyen-docs-business-accounts-oauth-flow]] — 2026-09-15 third-party-provider open-banking OAuth and separate account-holder consent-ID flow for Business Accounts, with five-minute code, rotating refresh token and approval boundary; distinct from Partner OAuth and external-individual account verification.


- [[source-adyen-docs-business-accounts-transaction-rules-create-and-manage]] — 2021-modified, 2026-09-15-captured Configuration API guide for outgoing Business Accounts external-transfer rule creation, readback, entity-specific override/bypass and activation; internal transfers excluded, and the PATCH example has a restriction-nesting mismatch.


- [[source-adyen-docs-business-accounts-compliance-guidelines-vulnerable-users]] — 2026-09-15 UK/Ireland Adyen partner staff guide for recognizing and supporting potentially vulnerable Business Accounts users, including staff coverage, support methods, consent and factual recordkeeping; it is not legal advice.


- [[source-adyen-docs-business-accounts-transfer-funds-internally]] — 2026-12-27 · The December 27 Adyen Business Accounts guide explains how to initiate and track internal direct debits between balance accounts on the same platform.


- [[source-adyen-docs-business-accounts-compliance-guidelines-account-statements]] — 2026-12-27 · Adyen’s guide captured on 2026-12-27 covers statement templates for EU and US Bank Accounts, UK Business Accounts and Adyen Issuing card programs.


- [[source-adyen-docs-business-accounts-send-funds-transfer-routes]] — 2026-12-27 · Adyen Business Accounts guidance covers Configuration API transfer route calculation by country or region and by specific counterparty before sending funds to a third-party bank account.


- [[source-adyen-docs-business-accounts-transactions]] — 2023-modified, 2026-09-15-captured Transfers API transaction-query guide for scope/filter/pagination, signed amounts, pending/booked status and booking/value dates; endpoint also covers Platforms, Issuing and Payouts contexts, and booked is not beneficiary bank receipt.


- [[source-adyen-docs-business-accounts-transaction-rules]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts pilot guide covers transaction rules for outgoing third-party bank transfers.


- [[source-adyen-docs-business-accounts-register-sca-devices]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers SCA device registration with the Authentication SDK and distinguishes the recommended /scaDevices flow from deprecated /registeredDevices.


- [[source-adyen-docs-business-accounts-sca-for-transaction-history]] — 2026-12-27 · Adyen Business Accounts guide to Authentication SDK SCA for EEA and UK users retrieving balance-account transaction history through the Transfers API.


- [[source-adyen-docs-business-accounts-send-funds-approve-cancel-transfers]] — 2026-12-27 · Adyen Business Accounts guide to approving or canceling transfers submitted for additional team review, including EEA and UK authentication requirements.


- [[source-adyen-docs-business-accounts-view-transfers-details]] — 2019-modified, 2026-09-15-captured Customer Area/Transfers API guide to list and inspect Business Accounts transfer states and download instruction-confirmation letters; list examples conflict with stated query constraints, and a letter is not bank-receipt proof.


- [[source-adyen-docs-business-accounts-send-funds]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers outbound business payments to third-party bank accounts and the requirements for each transfer route.


- [[source-adyen-docs-business-accounts-third-party-transfer-webhooks]] — 2026-09-15 Business Accounts Transfer-webhook examples for third-party incoming funds, direct debit requests and outgoing bank transfers, including accounting versus tracking states, ETA/tracing, refusal, failure and return boundaries.


- [[source-adyen-docs-business-accounts-send-funds-verify-counterparty]] — 2026-09-15 Business Accounts EU/UK domestic outgoing-transfer recipient name-check guide; API role, response/user-confirmation flow and test simulation are distinct from transfer execution or bank receipt.


- [[source-adyen-docs-business-accounts-manage-sca-devices]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers recommended scaDevices and scaAssociations operations alongside deprecated registeredDevices workflows for SCA device management.


- [[source-adyen-docs-business-accounts-business-account-statement]] — 2026-09-15 CAMT.053 Business Account statement setup, webhook download, XML/code mapping and optional summarized-file reference; statements support reconciliation but do not prove a specific account's funds or user-facing statement delivery.


- [[source-adyen-docs-business-accounts-send-funds-ideal-integration]] — 2026-12-27 · The December 27, 2026 Adyen Business Accounts guide covers the iDEAL account-to-account issuer integration for online checkout in the Netherlands.


- [[source-adyen-docs-business-accounts-use-transfer-limits-balance-accounts]] — 2026-12-27 · The December 27, 2026 Adyen Business Accounts guide covers Configuration API limits on outgoing external transfers from a user’s linked balance account.


- [[source-adyen-docs-business-accounts-send-funds-make-transfer-request]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers third-party bank transfer requests, including EEA and UK authentication requirements.


- [[source-adyen-docs-business-accounts-sca-for-funds-transfers]] — 2026-12-27 · The 2026-12-27 Adyen Business Accounts guide covers Authentication SDK SCA for EEA and UK funds transfers at initiation or reviewer approval.


- [[source-adyen-docs-business-accounts-account-structure-resources-platform-account-structure]] — 2026-09-15 platform-versus-user resource map and distinct liable/user/instrument-linked balance-account roles; its multiple-Business-Accounts-per-balance-account statement conflicts with the captured one-number/one-bankAccount-instrument creation guides.


- [[source-adyen-docs-business-accounts-manage-access]] — 2023-modified, 2026-09-15-captured Business accounts Customer Area user and web-service credential role guide, including sole-proprietor IBAN PII and Transfers API v1 scope; roles do not prove access or operations.


- [[source-adyen-docs-business-accounts-verification-requirements]] — 2026-12-27 · The 2026-12-27 Adyen Business accounts guide covers verification data and distinguishes US custom onboarding disclosures across financial products from Business account opening requirements.


- [[source-adyen-docs-business-accounts-integration-checklist]] — 2023-modified, 2026-09-15-captured Business Accounts integration/go-live checklist for platform prerequisites, resource/credential/webhook setup, added verification and separately replicated live configuration with end-to-end checks; checklist steps are not live-operation proof.


- [[source-adyen-docs-business-accounts-verification-overview-capabilities]] — 2024-modified, 2026-09-15-captured Business Accounts account-holder capability guide for issueBankAccount and third-party flow permissions, requested/allowed/enabled flags, and pending/invalid verification deadline exceptions; flags do not prove an opened account.


- [[source-adyen-docs-business-accounts-onboard-users]] — 2024-modified, 2026-09-15-captured Business accounts API-only onboarding and v4 source-of-funds/country-data guidance; submission starts verification, not account opening.


- [[source-adyen-docs-business-accounts-manage-balance-accounts]] — 2026-09-15-modified Configuration API guide to create, view, update and permanently close account-holder-linked balance accounts; zero balance gates closure, while TEST resource/status/currency examples are not funded or usable Business Account proof.


- [[source-adyen-docs-business-accounts-verification-requirements-data-formats-per-country]] — 2024-modified, 2026-09-15-captured country/entity data-format tables for verification inputs across Platforms and Issuing; rows are examples, not Business Accounts eligibility or KYC approval.


- [[source-adyen-docs-business-accounts-verification-requirements-reference-additional-products]] — 2023-modified, 2026-09-15-captured FATCA/CRS, industry-code and SOF information guide for Business accounts (SOF also Issuing), with US exception, approval gates and field-path inconsistency; not KYC approval proof.


- [[source-adyen-docs-business-accounts-create-business-accounts]] — 2024-modified, 2026-09-15-captured Business Accounts guide for the verified-account-holder bankAccount payment-instrument creation flow, dated NL/US currency constraints and one-number-per-balance-account limit; examples are not live account or funds proof.


- [[source-adyen-docs-business-accounts-verification-overview]] — 2023-modified, 2026-09-15-captured Business Accounts KYC/capability process for asynchronous checks, data-review triggers, LEM-v3/v4 verification deadlines and permission loss.


- [[source-adyen-docs-business-accounts-verification-overview-data-review-process]] — 2023-modified, 2026-09-15-captured legal-entity periodic-review guide for deadline/capability webhooks, onboarding-v3/v4 proactive requests and user confirmation plus error resolution; request/confirmation is not KYC approval.


- [[source-adyen-docs-business-accounts-verify-account-holder]] — 2026-09-15 Open Banking/AISP route and report guide for an unregistered external individual's bank-account verification across Platforms, Marketplaces or Classic; it is not registered account-holder capability verification or Business Account opening proof.


- [[source-adyen-docs-business-accounts-kyc-verification-codes-remediating-actions]] — 2021-modified, 2026-09-15-captured KYC remediating-action code catalog for verificationErrors/subErrors, with conditional entity/field messages and duplicate `2_198` mapping; action codes do not prove approval or authorize retries.

- [[source-adyen-docs-business-accounts-kyc-verification-codes]] — 2021-modified, 2026-09-15-captured account-holder capability verification-code overview for Platforms/Issuing scope, three code layers, channels, roles and problems-array location; action availability is conditional and codes do not prove verification.



- [[source-adyen-docs-business-accounts-onboard-users-terms-of-service]] — 2026-09-15 Business Accounts onboarding ToS flow for webhook requirement, test/live document types, generated document IDs, authorized individual signer and acceptance-record readback.


- [[source-adyen-docs-business-accounts-kyc-verification-codes-general-verification-errors]] — 2023-modified, 2026-09-15-captured general verificationErrors code catalog under Business accounts KYC, also naming Platforms/Issuing scope and linking suberror/action references; not account-approval proof.


- [[source-adyen-docs-business-accounts-verification-requirements-document-requirements]] — 2023-modified, 2026-09-15-captured Business accounts document-upload reference for conditional KYC evidence by person/entity/bank, onboarding-v4 selfie, country/age/format exceptions and unresolved photo-ID file-count conflict.


- [[source-adyen-docs-business-accounts-manage-legal-entities]] — 2024-modified, 2026-09-15-captured LEM API v3/Customer Area guide to create, view, patch and type-change legal-entity resources for Business accounts onboarding, with PII role and verification-rerun limits; resource creation is not account-opening proof.


- [[source-adyen-docs-business-accounts-manage-account-holders]] — 2023-modified, 2026-09-15-captured Configuration API/Customer Area guide for legal-entity-linked account holders, capability/verification flags, zero-balance ordered closure and KYC roles; mixed capability examples and missing suspension section limit procedure inference.


- [[source-adyen-docs-business-accounts-kyc-verification-codes-sub-errors]] — 2023-modified, 2026-09-15-captured verification suberror family/table reference for Platforms or Issuing integrations, with code-specific remediating-action links and a setup-stop affiliation row.


- [[source-adyen-docs-business-accounts-account-structure-resources]] — 2021-modified, 2026-09-15-captured Business accounts resource map for regional balance platform, account holder/legal entity, balance accounts and bankAccount payment instrument; two-account prose conflicts with a one-account example, and setup is not account-opening proof.

- [[source-adyen-docs-business-accounts-account-structure-resources-legal-entity-management]] — 2026-09-15-captured Business Accounts LEM resource overview for legal entities, payout transfer instruments and supporting documents as verification inputs; resource creation is not verification, account-opening or payout proof.



- [[source-adyen-docs-business-accounts-get-started]] — 2022-modified, 2026-09-15-captured Business Accounts onboarding route for Platforms enablement, authentication, child implementation topics, test validation and separate live configuration; not proof of an opened account or transfer.


- [[source-adyen-docs-business-accounts]] — 2023-07-06-modified Business accounts landing page captured 2026-09-15 for product purpose, development warning, dated eligibility and child routes.

## Related

- [[adyen-financial-products]] — financial-products umbrella.
- [[adyen-platforms]] — platform integration context.

---
title: "Adyen for Platforms internal fund transfers"
type: concept
category: technology
tags: [adyen, platforms, internal-transfers, balance-accounts]
---

## Definition

An Adyen for Platforms internal fund transfer moves funds between balance accounts within a platform, including platform liable-to-user, same-user and different-user balance-account relationships. It is distinct from an external payout from a balance account to a user's verified bank-account transfer instrument. The overview routes to scheduled and on-demand initiation, return and webhook detail. [[source-adyen-docs-platforms-internal-fund-transfers]]

## Evidence boundary

The overview does not define currency, timing, role, failure or booked-status rules, and it does not prove that a particular transfer, return or bank payout occurred. Use the linked process and event guides for those details.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **On-demand internal transfers in Platforms.** Both dates describe a transfer instrument in the booking text, while the request procedure identifies a receiving balance account. These instructions do not establish a bank payout. For future API execution, the narrative uses the configured Balance Platform time zone as the default and the `executionDate.timezone` table specifies Europe/Amsterdam. The guide does not settle precedence. The 00:00–03:00 window is for checks, with processing subject to sufficient funds and any requested team approval. It does not guarantee booking in that interval. [[source-adyen-docs-platforms-internal-fund-transfers-on-demand-fund-transfers]]

**Optional team review.** The December Platforms guide directs API callers to verify HTTP 200 OK with no content on successful approval and cancellation requests. September specified the status code without describing the body. The response check alone does not prove that funds have moved. [[source-adyen-docs-platforms-internal-fund-transfers-approve-cancel-transfers]]

> [!warning] Contradiction
> **Payout Service on-demand transfers.** For the optional `referenceForBeneficiary` field, both dates specify letters and digits but show hyphens in curl. The example cannot establish that hyphens are accepted. [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-on-demand-fund-transfers]]

> [!warning] Contradiction
> **Read the transfer direction first.** The October 31, 2026 transfer-created wiki summary described `booked` too broadly as a deduction. The transfer-updated summary introduced status examples and specified a bank payout in its deduction conclusion. [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-created]] Both the September 15 and December 27 `balancePlatform.transfer.updated` examples show an outgoing bank payout as a deduction and an incoming ordinary internal transfer as a credit. Where present, `data.id` links back to the original transfer. The optional sequence number helps order updates. The webhook reference covers other categories as well. [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-updated]]

## Sources

- [[source-adyen-api-explorer-transfer-webhooks-latest-post-balanceplatform-transfer-updated]] — 2026-12-27 · The December 27, 2026 Adyen Transfer webhooks latest reference describes POST balancePlatform.transfer.updated notifications for transfer status changes, including internal transfer examples and delivery acknowledgement.


- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers]] — 2020-modified, 2026-09-15-captured Payout Service overview for scheduled or on-demand balance-account-to-balance-account movement and webhook/detail routes; orientation does not prove execution.


- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-return-transfers]] — 2020-modified, 2026-09-15-captured Payout Service guide for equal-amount returns of original internal push transfers by incoming ID, conditional cross-holder capabilities and webhook failure/outcome tracking; authorised response is not booked-return proof.


- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-on-demand-fund-transfers]] — 2026-12-27 · The 2026-12-27 Adyen Payout Service guide covers initiating on-demand internal balance-account transfers through Customer Area or the Transfers API and tracking their status through webhooks or Customer Area.


- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-internal-transfer-webhooks]] — 2026-09-15 Payout Service-path Transfer-webhook guide for two-sided internal balance-account received/authorised/booked legs and nested return modifications; TEST request/event amounts and IDs differ.


- [[source-adyen-docs-payouts-payout-service-internal-fund-transfers-scheduled-fund-transfers]] — 2020-modified, 2026-09-15-captured Payout Service account-to-account sweep guide for direction, roles, account-time-zone cron and amount gates, with separate configuration/execution webhooks; optional examples drift into bank-payout fields.


- [[source-adyen-docs-marketplaces-internal-fund-transfers]] — 2020-modified, 2026-09-15-captured Marketplace orientation to liable/user balance-account transfers, distinct external bank payouts and scheduled/on-demand/return/webhook process routes.


- [[source-adyen-docs-marketplaces-internal-fund-transfers-return-transfers]] — 2020-modified, 2026-09-15-captured Marketplace Transfers API guide for an equal-amount return of an original internal push transfer by incoming ID, with conditional cross-holder capabilities and webhook outcome tracking.


- [[source-adyen-docs-marketplaces-internal-fund-transfers-on-demand-fund-transfers]] — 2020-modified, 2026-09-15-captured Marketplace Customer Area/Transfers API internal balance-account guide for conditional capability gates, one extra approval, one-attempt future execution and two-sided booking evidence.


- [[source-adyen-docs-marketplaces-internal-fund-transfers-approve-cancel-transfers]] — 2020-modified, 2026-09-15-captured Marketplace optional transfer-review guide for approval, cancellation, 30-day expiry and webhooks; example payloads are bank transfers, not internal two-leg booking proof.


- [[source-adyen-docs-marketplaces-internal-fund-transfers-internal-transfer-webhooks]] — 2026-09-15-captured Marketplace Transfer-webhook guide for two-sided internal balance-account received, authorised and booked stages and nested return modifications; TEST examples have amount mismatch and do not prove bank payout.


- [[source-adyen-docs-marketplaces-internal-fund-transfers-scheduled-fund-transfers]] — 2020-modified, 2026-09-15-captured Marketplace account-to-account sweep guide for role/capability gates, account-time-zone cron, amount controls and two-sided booked-transfer evidence; optional examples drift into bank-payout fields.


- [[source-adyen-docs-platforms-internal-fund-transfers-return-transfers]] — 2020-modified, 2026-09-15-captured Platforms Transfers API guide for returning an original internal push transfer by ID and equal amount, with conditional cross-holder capabilities and webhook outcome tracking.


- [[source-adyen-docs-platforms-internal-fund-transfers-approve-cancel-transfers]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Transfers API guide covers optional team approval or cancellation of pending transfer requests and the associated review webhooks.


- [[source-adyen-docs-platforms-internal-fund-transfers-on-demand-fund-transfers]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers initiating on-demand internal balance-account transfers through Customer Area or the Transfers API and tracking their status through webhooks or Customer Area.


- [[source-adyen-docs-platforms-internal-fund-transfers-scheduled-fund-transfers]] — 2020-modified, 2026-09-15-captured Platforms guide for scheduled internal balance-account sweeps, account-time-zone cron, prerequisites, amount controls and separate creation versus booked-transfer evidence.


- [[source-adyen-docs-platforms-internal-fund-transfers]] — 2020-modified, 2026-09-15-captured Platforms orientation to internal balance-account transfers, distinct external payouts and process routes.

- [[source-adyen-docs-platforms-internal-fund-transfers-internal-transfer-webhooks]] — 2026-09-15 Transfer-webhook guide for separate outgoing/incoming balance-account legs, received-to-authorised-to-booked internal movement and nested return modifications; test examples have amount and ID inconsistencies, and no bank payout is shown.


## Related

- [[adyen-platforms]] — parent platform context.

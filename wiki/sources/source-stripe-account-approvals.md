---
title: "Stripe — Two-Party Approvals"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/account/approvals"
raw_files:
  - "stripe-account-approvals-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-introduces-approval-requests-in-public-preview-2026-11-07.md"
  - "stripe-account-approvals-2026-11-07.md"
tags: [stripe, approvals, account-administration, agent-keys, webhooks]
---

## December 29, 2026 · Set up two-party approvals

A matching `Require approval` rule pauses a sensitive Stripe account action for a designated reviewer. Approval triggers automatic execution, while denial discards the action without changes and `Block` rejects it outright.

- By default, only Administrators can create or edit rules. Only one active rule can apply per action. Reviewers cannot approve their own requests. Unapproved requests expire after 14 days. Single-user accounts can save two-party approval rules only with the `agent-tagged API keys` actor condition.
- Stripe returns `approval_required` and automatically submits a request when an agent-tagged key triggers review. The `v2.core.approval_request.approved` event records the decision. Use `v2.core.approval_request.succeeded` or `v2.core.approval_request.failed` to determine execution outcome.

November 7, 2026 listed subscription creation and cancellation generally, with cancellation among agent-key defaults (lines 17–23, 65–73). December 29, 2026 specifies Subscription API `create` or `cancel` for supported actions and `cancel` for that default, and adds approval rule creation, update and deletion to supported actions (lines 17–24, 66–74). The justification example changes `Stripe-Version` from `2026-10-28.preview` to `2026-12-16.preview` while retaining the same update operation and `reason` field (November lines 81–90, December lines 82–91). This example does not establish a migration requirement.

Evidence — [[raw/stripe-account-approvals-2026-12-29|Set up two-party approvals, December 29]] · December 29, 2026 lines 13–33, 35–61, 63–91 and 102–118.

Related — [[stripe]] · [[stripe-security]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes Dashboard rules for sensitive account actions. A matching **Require approval** rule pauses the action and creates an approval request for a designated reviewer. A **Block** rule rejects the action immediately. Reviewers cannot approve their own requests. Denial discards the action without changes. Requests that remain unapproved expire after 14 days.

## Rule and reviewer scope

- Administrators can create and edit rules by default. Rules can use amount, actor or rate conditions combined with `and` or `or`. Only one active rule can apply to a given action. Assign reviewers individually or by role. Only individually assigned team members receive review emails.
- Standard action coverage includes bank account changes, inviting an administrator, creating a PaymentIntent, refund, credit note or customer balance transaction, and creating or canceling a subscription. Approval for currency conversion, outbound payment, outbound transfer and payout creation applies only to actions initiated with an agent-tagged API key.
- Stripe maintains editable or deletable default rules for agent-tagged keys for refunds, subscription cancellation, outbound payments and transfers, payouts, and currency conversion. On a single-user account, a two-party approval rule can be saved only if the actor condition is **agent-tagged API keys**.
- Designated reviewers can approve or deny requests in the web Dashboard or in the Dashboard mobile app version 2.96.0 or later.

## API handling and outcome

When an action initiated with an agent-tagged API key triggers the approval flow, Stripe returns `approval_required` and automatically submits the request. Approval triggers automatic execution. The `v2.core.approval_request.approved` event records the review decision. Separate `v2.core.approval_request.succeeded` and `v2.core.approval_request.failed` events give the execution outcome. Creation, rejection, cancellation and expiration also have events.

The guide’s justification example updates an approval request with a `reason` at `POST /v2/core/approval_requests/{id}/update` using `2026-10-28.preview`. The header is specific to the example.

### August 2026 preview Approval Requests API

The August 26, 2026 changelog introduces Approval Requests v2 in public preview. Configured rules require human approval before selected sensitive Stripe actions, including creating charges, payouts, transfers or refunds, and updating subscriptions. The changelog lists the `v2.core.approval_request` events with suffixes `created`, `approved`, `rejected`, `canceled`, `expired`, `succeeded`, and `failed`. The separate [[raw/stripe-account-approvals-2026-11-07|November approvals guide]] defines `approved` as the review decision and `succeeded` and `failed` as the execution outcomes (November guide raw lines 101–113). Direct REST uses `Stripe-Version: 2026-08-26.preview`. The November guide above shows a separately pinned Update example. (Changelog raw lines 9–25, 29–41 and 141–150.)

> [!warning] Documented operation scope
> The introduction lists Create, Update, List, Retrieve and Cancel. The REST and SDK tables list only Update, List, Retrieve and Cancel or their binding equivalents. A caller-facing Create path, request and response remain unspecified. The capture gives no event ordering or delivery contract or observed execution. (Changelog raw lines 9–25 and 29–139.)

## Detail locators

- Supported actions and rule setup, including inactive save, reviewer settings and custom instructions, appear at raw lines 13–50. Review and agent defaults appear at raw lines 52–73.
- Agent API handling and justification appear at raw lines 75–90. Security history and Workbench Logs appear at raw lines 92–99. Event names and single-user accounts appear at raw lines 101–117.

## Related

- [[ai-developer-tools]] covers agent tooling.

## Raw Sources

- [[raw/stripe-account-approvals-2026-12-29|December 29, 2026 · Set up two-party approvals]]

- [[raw/stripe-changelog-dahlia-2026-08-26-introduces-approval-requests-in-public-preview-2026-11-07|August 26, 2026 preview Approval Requests API changelog]]
- [[raw/stripe-account-approvals-2026-11-07|Stripe two-party approvals guide, captured November 7, 2026]]

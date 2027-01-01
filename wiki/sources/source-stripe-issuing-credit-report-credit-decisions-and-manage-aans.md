---
title: "Stripe Issuing — Report credit decisions and manage adverse action notices"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/report-credit-decisions-and-manage-aans"
raw_files:
  - "stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-12-29.md"
  - "stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-11-07.md"
tags: [stripe, issuing, credit-underwriting, adverse-action-notices, charge-cards]
---

## December 29, 2026 · Report other credit decisions and manage adverse action notices

Stripe directs Issuing platforms to record completed credit applications through `create_from_application` and report decisions within 30 days through `report_decision`. Rejections require an adverse action notice (AAN) with the principal reasons, while approvals also require setting `credit_limit_amount` in CreditPolicy.

- After `additional_information_requested`, report a new record for the same connected account if the application becomes complete within 30 days. Set `submitted_at` to completion and report the new decision within 30 days. Otherwise reject the original record with `incomplete_application` and send an AAN. Stripe Compliance might flag inaction.
- Report proactive decisions in one `create_from_proactive_review` call without a `decision_deadline`. Update CreditPolicy separately for limit changes or closure. Reductions and closures require AANs. Consult Stripe Compliance before rare policy exceptions, record the original decision and rationale, and resolve application exceptions before reporting. Use `/correct` for reporting mistakes and update CreditPolicy if the correction changes the limit or status.

> [!warning] Contradiction
> The guide and response comment specify 30 days, but the example’s `submitted_at` and `decision_deadline` are 28.5 days apart (lines 22, 63–66).

On November 7, 2026, the incomplete-application example used `debt_to_cash_balance_ratio_too_high`, the warning said `rejected`, and the proactive exception prose said `no action`. On December 29, 2026, these read `incomplete_application`, `application_rejected`, and `no_changes`, matching the existing instructions or requests (both captures, lines 117–130, 152–161, 192–203). The 30-day rules and AAN triggers stayed the same. Revised example IDs and `decided_at` values introduce no new requirement (both captures, lines 22–24, 43–80, 113–117, 136–144).

Evidence — [[raw/stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-12-29|Report other credit decisions and manage adverse action notices, December 29]] · December 29, 2026, lines 20–87 for application decisions, 89–130 for withdrawals and incomplete applications, 132–210 for proactive reviews, exceptions and corrections, and 212–250 for notice senders and Charge Card templates.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide documents CreditUnderwritingRecord application and proactive decisions, corrections, and Charge Card adverse action notices (AANs). See [[stripe-issuing#Overview]], [[source-stripe-issuing-credit-manage-credit-terms|the companion CreditPolicy guide]], and [[source-stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions|separate regulatory decision data]] (decision guide raw lines 5–24).

## Applications and incomplete records

- For a submitted application, the guide directs the platform to `create_from_application`, then `report_decision` within 30 days. Approval also requires setting the CreditPolicy `credit_limit_amount`. Rejection for a new line or increase uses `application_rejected`, one to four principal reasons consistent with bank-approved policy, and a written explanation for `other`. Reported reasons go into the AAN. The example’s `submitted_at` and `decision_deadline` are 28.5 days apart, although the prose and fixture comment say 30 days (raw lines 20–87).
- Record a withdrawal as `withdrawn_by_applicant`. For an incomplete application, use `additional_information_requested`. If the extra information arrives within 30 days and completes the application, create a new record for the same connected account with `submitted_at` reflecting completion, and decide within 30 days of that completed application. If it remains incomplete after 30 days, use the original record to report `application_rejected` and send an AAN. The prose says to use `incomplete_application`, and the adjacent fixture uses `debt_to_cash_balance_ratio_too_high`. The capture leaves these example differences unresolved (raw lines 89–130).

## Proactive review, exceptions, and correction

- Proactive review uses `create_from_proactive_review` to submit the decision in one step with no `decision_deadline`. The guide separately calls for updating the CreditPolicy for a changed limit or setting `status=inactive` for a closed credit line. It marks proactive reduction and closure as requiring AANs. The no-action request uses `no_changes`, including the exception example whose prose says “no action” (raw lines 132–162, 190–204).
- The guide requires Stripe Compliance consultation before a rare exception to written bank-approved credit policy. Record the original policy decision type and exception rationale. It says to resolve the exception before reporting the final application decision. Use the separate `/correct` endpoint to override an existing erroneous application or decision, and update the CreditPolicy if the correction changes its limit or status (raw lines 164–210).

## Notice sender and templates

Stripe describes a managed no-code notice route that sends when a reported trigger is received, with Dashboard previews and sender-specific text when using its default domain. A platform sending its own notices submits templates for approval and retains the legal disclosures and critical information in the templates. See the [[raw/stripe-issuing-commercial-compliance-issuing-regulated-customer-notices-2026-11-07|related regulated notices navigation]] and [[source-stripe-get-started-account-email-domain#November 2026 Stripe customer email domain setup|custom email domain guidance]] (decision guide raw lines 212–226).

The four Charge Card templates cover rejection for a new account, rejection of a requested increase, platform-initiated reduction, and credit line closure. They show sponsor-specific ECOA disclosures and reason descriptions drawn from API documentation. The capture provides the templates and trigger guidance, with delivery and any individual compliance outcome outside the examples (raw lines 228–334).

## Raw Sources

- [[raw/stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-12-29|December 29, 2026 · Report other credit decisions and manage adverse action notices]]

- [[raw/stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-11-07|November 7, 2026 capture]]

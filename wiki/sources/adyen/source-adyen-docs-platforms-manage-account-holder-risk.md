---
title: "Adyen platform account-holder risk management"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/manage-account-holder-risk"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/manage-account-holder-risk/2026-12-27.md"
  - "adyen/docs/platforms/manage-account-holder-risk/2026-09-15.md"
tags: [adyen, platforms, score, account-holder-risk, payouts]
---

## Overview

Adyen for Platforms uses Score to flag unusual account-holder activity for review or automated action. Customer Area operators need Merchant Marketplace Risk for case review and direct actions, and Merchant Marketplace Risk Admin for rules and automated actions. The guide says Score is included by default for platforms created after October 2024. Its stated rollout starting October 31, 2026 does not confirm access for a particular platform (December 27, lines 21–31).

## Key takeaways

Under Account holders > Account holder risk, administrators can configure rules to take no automated action, bump the KYC tier or disable payouts when a signal triggers a rule. Automated actions shows the log. Flagged cases appear in Case management (lines 33–76).

In account holder details, Score > Take action lets reviewers change case queues, block or re-enable payouts, trust linked accounts, suspend or close the account. Suspension and closure require a reason. Add only confirmed fraudulent users’ KYC values to high risk lists (lines 86–103, 133–242).

Reviewers can mute false positives for a week, month, year or indefinitely. Excluding an irrelevant KYC value from account linking is permanent (lines 105–131).

Optional risk notifications require a receiving server that accepts webhooks, a Configuration webhooks subscription and enablement through Adyen. The test example distinguishes the changing calculation ID from the account-holder ID (lines 244–291).

> [!info] Documentation changes
> On 2026-09-15, the guide routed rules, the automated actions log, cases and high risk lists through Score, with View default filters offered when no cases were open (lines 35–37, 60–68, 143–157). On 2026-12-27, it routes these through Account holders > Account holder risk, while individual actions still use Score > Take action (lines 37–39, 62–70, 90–91, 148–162). The revised navigation does not establish that the old routes disappeared. The September guide listed suspension without specifying a reason requirement (lines 84–98). December adds account closure and explicitly requires a reason for either action, with selection tables covering administrative closure as well as suspected misconduct and other risks (lines 95–103, 164–242). Both captures retain the same roles and rollout wording, confirmed-fraud restriction for high risk KYC values, permanent exclusion from account linking and conditional webhook setup (2026-09-15, lines 27–29, 97, 114–126, 159–173 and 2026-12-27, lines 29–31, 99, 119–131, 244–260). Neither establishes when the revised procedures took effect or whether rollout completed.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms **Score** guide describes reviewing account-holder risk cases and configuring rules or actions in Customer Area after signals of possible fraud or other unusual activity. The snapshot was captured 2026-09-15 despite 2020-12-22 last-modified metadata; it also describes an October 2026 planned Score enablement, so availability must be checked for the actual platform. A risk score, flag, review label or example webhook is not proof of fraud, KYC verification, capability approval, payout execution or funds receipt.

### Key takeaways · 2026-09-15

- **Roles and availability:** `Merchant Marketplace Risk` is listed for reviewing cases and direct actions; `Merchant Marketplace Risk Admin` for risk rules and automated actions. The page says Score is default for platforms created after October 2024 and describes an October 31, 2026 enablement for all Adyen for Platforms merchants. That dated future rollout statement does not prove a given platform's current access.
- **Rules and automatic effects:** a rule can affect risk score at a selected level or trigger `None`, `Bump KYC tier`, or `Disable payouts`. Its automated-actions log helps operators review what happened and whether to unblock or retain a block. Disabling payouts is an operational control; neither rule configuration nor a log entry proves a payout occurred or that an account's verification status changed in a specified way.
- **Case review and direct effects:** flagged signals create open cases; the dashboard shows open/reviewed/suspicious queues, linked users and risk context including processed volume and overall score. A reviewer may mark a case Reviewed or Suspicious, block/re-enable payouts, suspend an account, add confirmed-fraud KYC values to a high-risk list, or trust linked accounts. These are different actions; moving a case queue is not the same as changing payout capability or establishing fraud.
- **False positives and permanent exclusions:** an irrelevant signal can be muted for a week, month, year or indefinitely. A KYC value can be excluded from linked-account identity matching when irrelevant, but the guide says this exclusion **cannot be undone and is permanent**. High-risk lists may hold email, phone, personal data, bank account, address or tax ID attributes; the direct-action text limits adding high-risk KYC values to **confirmed fraudulent users**.
- **Webhook setup and identity:** `balancePlatform.score.triggered` is optional and needs a server receiving/accepting webhooks, Configuration webhook subscription and Adyen-contact enablement. In the example, `data.id` identifies a **score calculation/recalculation** and changes each time; it is not the account-holder ID shown separately in `data.accountHolder.id`. The example test payload, score and `automatedActions` are illustrative, not live action proof.

### Detail locators · 2026-09-15

- Raw lines 15–29: Score purpose, two Customer Area roles, optional risk-signal webhooks and dated rollout language.
- Raw lines 31–62: rule creation, risk-score impact, `Bump KYC tier`/`Disable payouts` choices and automated action log.
- Raw lines 64–99: case queues, dashboard content and direct actions with confirmed-fraud qualifier.
- Raw lines 100–126: signal muting and permanent exclusion of KYC values from linked identities.
- Raw lines 128–166: high-risk-list attributes/manual or CSV additions and conditional webhook enablement.
- Raw lines 168–204: sample `balancePlatform.score.triggered` payload and score-calculation versus account-holder identifiers.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — platform account-holder, verification and payout boundaries.
- [[adyen-risk-management]] — broader Adyen risk-management concepts, distinct from this platform Score case workflow.

## Raw Sources

- [[raw/adyen/docs/platforms/manage-account-holder-risk/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/manage-account-holder-risk/2026-09-15|Account-holder risk management, fetched 2026-09-15]]

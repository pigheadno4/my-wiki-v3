---
title: "Adyen financial-product notification and reporting to Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/compliance-financial-products/reporting-to-adyen"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/compliance-financial-products/reporting-to-adyen/2026-12-27.md"
  - "adyen/docs/platforms/compliance-financial-products/reporting-to-adyen/2026-09-15.md"
tags: [adyen, platforms, financial-products, compliance, reporting]
---

## Overview

The 2026-12-27 Adyen for Platforms guide covers notifications and periodic reports for platforms offering financial products. It provides compliance guidance and disclaims legal advice (lines 19–21).

## Key takeaways

Notify Adyen within 1–2 business days of the specified events. For a Security, Regulatory or Legal Complaint, complete the dedicated complaints template and email it to complaintreports@adyen.com (lines 25–27). Raise the listed support circumstances through normal Adyen support, including suspicious activity reported by users or platform systems. Notifications that can be made by API request require no additional reporting (lines 29–37).

Report daily when relevant events occur for available services. Accounts and Issuing fraud reports include incident or dispute counts and reason codes or descriptions. Use the Disputes API or an email address Adyen supplies. Issuing alone requires reports of blocked, stolen, lost or damaged cards (lines 41–52).

To the extent applicable law permits, report all user complaints about Adyen products quarterly from the first live user’s onboarding. Email Adyen’s template to complaintreports@adyen.com by 10 January, 10 April, 10 July and 10 October. Determine whether each complaint is upheld before closure (lines 56–96). UK and Ireland reports also cover aggregate vulnerability figures and additional support request outcomes. Annually share vulnerability patterns the platform believes may warrant Adyen’s attention or action (lines 98–112).

> [!info] Documentation changes
> The 2026-09-15 guide required platforms receiving a Security, Regulatory or Legal Complaint to notify Adyen within 1–2 business days using the dedicated template (lines 25–27). It already specified complaintreports@adyen.com for quarterly submissions (lines 91–96). The 2026-12-27 guide explicitly instructs platforms to complete and email the template to that address for immediate notice within the same deadline (lines 25–27). Neither capture requires naming or notifying a regulator. The clarification establishes no effective date.
>
> The summary of the 2026-09-15 capture described unresolved requests, disputed unauthorized payments, material incidents or breaches and material user non-compliance too imprecisely. Both guides require normal Adyen support within 1–2 business days when the platform, acting reasonably, cannot resolve a user’s request. A merely pending request does not establish that condition. Unauthorized payments include those disputed by users, and statement errors also qualify. A user dispute is not a prerequisite. The triggers include a material incident, a potential security breach or a personal data breach. The platform need not await confirmation of a security breach. Material user non-compliance qualifies when the platform knew or reasonably should have known about it (2026-09-15, lines 25–35 and 2026-12-27, lines 25–35).
>
> Both captures also cover unauthorized use, loss or theft of personal security credentials, potential fraud and illegal or suspicious activity reported by users or platform systems. Suspicious activity qualifies independently of confirmed illegality. The API notification exception remains unchanged (2026-09-15, lines 29–37 and 2026-12-27, lines 29–37). Daily, quarterly and UK and Ireland reporting guidance remains unchanged (2026-09-15, lines 39–112 and 2026-12-27, lines 39–112).

## Related

- [[adyen]] · [[adyen-financial-products]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms financial-products compliance-guideline page (last modified 2024-01-10; captured 2026-09-15) describes when a platform offering financial products is asked to notify Adyen and what it is asked to report daily or quarterly. It expressly says it is not legal advice. Its timings, channels and product or country qualifications are statements from that dated page, not proof of a platform's fulfillment, current legal duties or current Adyen policy. See [[adyen]], [[adyen-financial-products]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Event notification:** The page says platforms must notify Adyen immediately, defined there as within 1–2 business days, for a Security, Regulatory or Legal Complaint, using the dedicated complaints-reporting template. It also lists support circumstances to raise through normal Adyen support lines: unresolved user support requests, unauthorized credential use or fraud/suspicious activity, disputed unauthorized payments or statement errors, material incidents or breaches, and material user non-compliance. It says an API request that itself makes a notification, such as blocking or terminating an account, needs no additional reporting. See raw lines 23–37 for exact triggers and routes.
- **Daily reports:** When relevant instances occur for an available service, the page calls for daily fraud-related incident/dispute counts and reason codes/descriptions for Accounts and Issuing. For fraud reporting it offers the Disputes API or an email address communicated by Adyen. Issuing alone has a blocked, stolen, lost or damaged cards report including instrument ID, scheme status and platform action. See raw lines 39–52; the page does not say every platform has every service.
- **Quarterly complaints:** To the extent applicable law does not prohibit it, the page asks for quarterly reporting to Adyen of users' complaints relating to Adyen products, using Adyen's template. The period starts when the first user is onboarded in the live environment. The listed fields include complaint dates/status/outcome, user and legal-entity references, country, product/category and resolution steps. It says to send the template to complaintreports@adyen.com by 10 January, 10 April, 10 July and 10 October. See raw lines 54–96.
- **UK and Ireland vulnerable-user reporting:** The page adds quarterly vulnerable-user totals and categorized counts, plus outcomes of requests for additional support, on the same complaints-reporting deadlines and recipient. It says only total figures for vulnerable users are required, and calls for an annual sharing of vulnerability patterns the platform believes may need Adyen's attention. This is a UK/Ireland section, not a global reporting recipe. See raw lines 98–112.

### Detail locators · 2026-09-15

- Non-legal-advice notice and financial-products platform scope: pinned raw lines 15–21.
- Notification triggers, support channel and API-request exception: pinned raw lines 23–37.
- Daily Accounts/Issuing fraud and Issuing-only card reports: pinned raw lines 39–52.
- Quarterly complaint fields, recipient and calendar deadlines: pinned raw lines 54–96.
- UK/Ireland vulnerable-user figures, recipient and annual pattern sharing: pinned raw lines 98–112.

### Related · 2026-09-15

- [[adyen-financial-products]] — main financial-products concept and reciprocal source route.
- [[adyen-platforms]] — parent platform context.

## Raw Sources

- [[raw/adyen/docs/platforms/compliance-financial-products/reporting-to-adyen/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/compliance-financial-products/reporting-to-adyen/2026-09-15|Adyen notification and reporting guidance, captured 2026-09-15]]

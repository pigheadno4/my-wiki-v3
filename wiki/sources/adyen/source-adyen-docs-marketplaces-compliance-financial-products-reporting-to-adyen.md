---
title: "Adyen Marketplace financial-product notifications and reporting"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/compliance-financial-products/reporting-to-adyen"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/compliance-financial-products/reporting-to-adyen/2026-12-27.md"
  - "adyen/docs/marketplaces/compliance-financial-products/reporting-to-adyen/2026-09-15.md"
tags: [adyen, marketplaces, financial-products, compliance, reporting]
---

## Overview

Adyen’s 2026-12-27 guide covers notifications and reporting for marketplaces offering financial products. It provides compliance guidance and disclaims legal advice (lines 19–21).

## Key takeaways

Within 1–2 business days of receiving a Security, Regulatory or Legal Complaint, the marketplace must email the completed dedicated template to complaintreports@adyen.com. Use normal Adyen support lines within the same period for requests the marketplace reasonably cannot resolve, unauthorized use, lost or stolen credentials, potential fraud, illegal or suspicious activity, unauthorized payments or statement errors, material incidents, potential security breaches, personal data breaches and material user non-compliance the marketplace knew or reasonably should have known about. Notifications that can be made through API requests require no additional reporting (lines 25–37).

When relevant events occur, report Accounts and Issuing fraud counts and reasons daily through the Disputes API or an email address Adyen supplies. Only Issuing requires daily reports of blocked, stolen, lost or damaged cards (lines 39–52).

Unless applicable law prohibits it, report all user complaints about Adyen products quarterly from first live user onboarding. Send Adyen’s template to complaintreports@adyen.com by 10 January, 10 April, 10 July and 10 October. Determine whether each complaint is upheld before closure (lines 54–96).

UK and Ireland reports add vulnerability totals and category counts. The guide lists support outcomes but specifies totals only for vulnerable users. Annually share identified vulnerability patterns in the marketplace’s customer base that it believes may require Adyen’s attention or further action (lines 98–112).

> [!info] Documentation changes
> On 2026-09-15, lines 25–27 required marketplaces to notify Adyen of Security, Regulatory or Legal Complaints within 1–2 business days using the dedicated template and linked to general complaint instructions. The guide specified complaintreports@adyen.com for quarterly reports at lines 91–96 and 108. On 2026-12-27, lines 25–27 explicitly direct the marketplace to complete the immediate complaint template and email it to that mailbox within the same 1–2 business days. Neither capture establishes when that instruction took effect or requires naming a regulator in any capacity. Regulatory describes a complaint category. The earlier summary narrowed the API exception to notifications made through an API. Both captures at line 37 exempt notifications that can be made through API requests from additional reporting. Support wording changed without an evident change in triggers or channel (2026-09-15 and 2026-12-27, lines 29–35). Daily, quarterly and UK and Ireland reporting instructions remain unchanged, including the direction to use Adyen’s provided quarterly template. The captures do not establish that the form itself stayed identical (2026-09-15 and 2026-12-27, lines 39–112).

## Related

- [[adyen]] · [[adyen-financial-products]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Marketplace financial-products compliance-guideline page, last modified 2024-01-10 and captured 2026-09-15, describes when a marketplace offering financial products is asked to notify Adyen and submit daily or periodic reports. The page expressly says it is not legal advice. Its timing, channels and region/product conditions are dated Adyen guidance, not proof of present legal duties, current policy or any platform's reporting performance. See [[adyen-financial-products]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Event notification:** The page says platforms must notify Adyen immediately, defined as within 1–2 business days, for Security, Regulatory or Legal Complaints through a dedicated template. It sends unresolved user support, unauthorized credentials/fraud, disputed unauthorized payments or statement errors, material incidents/breaches and material user non-compliance through normal support lines. If a qualifying notification is made through an API request, such as account block/termination, the page says no additional reporting is needed. See pinned raw lines 23–37.
- **Daily reports are service-qualified:** For relevant events, the page asks for daily Accounts/Issuing fraud incident or dispute counts and reason codes/descriptions, via Disputes API or an email channel communicated by Adyen. It lists a separate Issuing-only report for blocked/stolen/lost/damaged cards, with instrument ID, scheme status and marketplace action. Do not apply the Issuing report to a platform without Issuing. See pinned raw lines 39–52.
- **Quarterly complaint reporting:** To the extent applicable law does not prohibit it, the marketplace is asked to report Adyen-product user complaints each quarter using Adyen's template. The reporting period starts when its first user is onboarded live. Listed fields include receipt/acknowledgement/resolution dates, status and upheld/not-upheld determination, user/entity/country, product/category and resolution steps. The page gives 10 January, 10 April, 10 July and 10 October deadlines and a named complaints mailbox. These are page-snapshot instructions, not proof of submission. See pinned raw lines 54–96.
- **UK and Ireland addition:** The section asks for vulnerable-user totals, four-driver category counts and outcomes of specific support requests with the same quarterly deadlines, plus annual sharing of patterns that may warrant Adyen attention. It also says only total figures for vulnerable users are required, leaving the intended granularity of support-request outcomes less clear; do not infer that identifiable user-level vulnerability files must be sent. The region qualifier applies to this addition, not all marketplaces. See pinned raw lines 98–112.

### Detail locators · 2026-09-15

- Dated source, financial-products scope and legal-advice disclaimer: pinned raw lines 15–21.
- Complaint and support notification triggers/channels, API-request exception: pinned raw lines 23–37.
- Accounts/Issuing fraud and Issuing-only card reporting: pinned raw lines 39–52.
- Quarterly Adyen-product complaint fields, live-start trigger, recipient and dates: pinned raw lines 54–96.
- UK/Ireland vulnerable-user counts, outcome wording, totals qualifier and annual patterns: pinned raw lines 98–112.

### Related · 2026-09-15

- [[adyen-financial-products]] — reciprocal financial-products concept.
- [[source-adyen-docs-platforms-compliance-financial-products-reporting-to-adyen]] — same dated guidance under the Platforms path.
- [[source-adyen-docs-marketplaces-compliance-financial-products-vulnerable-users]] — separate UK/Ireland staff support and factual-recording guidance.

## Raw Sources

- [[raw/adyen/docs/marketplaces/compliance-financial-products/reporting-to-adyen/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/compliance-financial-products/reporting-to-adyen/2026-09-15|Marketplace reporting-to-Adyen guidance, captured 2026-09-15]]

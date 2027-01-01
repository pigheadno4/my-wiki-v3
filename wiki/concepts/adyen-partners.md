---
title: "Adyen Partners"
type: concept
category: technology
tags: [adyen, partners, integrations, plugins]
---

## Definition

Adyen's partners documentation is for organizations building integrations, such as plugins, through which their customers can accept Adyen payments. The 2026-09-15 landing-page snapshot routes applicants to a Partnerships-team-reviewed application and describes later Partner Portal access for customer-account and commission operations. It does not grant partnership approval or specify the commercial contract, seller/merchant-of-record identity, account permissions, or money flow. [[source-adyen-docs-partners]]

## Integration route

The landing page points to required versus optional partner-integration components, a separate integration checklist, and development/API resources. The specific technical and permission requirements belong to those linked guides; this overview does not define OAuth scopes, credentials, merchant onboarding or payment outcomes.

## December 27, 2026 guide revisions

**Plugin directory.** Adyen describes the first group of plugins as built and maintained by Adyen. Both the September and December directories describe the second group as built with partners. The earlier wiki summary assigned ownership too broadly. Check responsibility for each integration separately. December’s expanded directory includes Amadeus Outpayce, Flooid and VTEX. A new listing alone does not date a launch or establish compatibility. [[source-adyen-docs-plugins]]

## Sources

- [[source-adyen-docs-plugins]] — 2026-12-27 · The 2026-12-27 Adyen Plugins directory covers pre-built commerce integrations for online and in-person payments and directs readers to individual plugin guides for feature support.


- [[source-adyen-docs-partners-application-information]] — 2023-modified, 2026-09-15-captured partner `applicationInfo` API-request metadata guide distinguishing technology-platform name from service-integrator name, with request examples and value-consistency rules; not a partnership application or payment/permission proof.


- [[source-adyen-docs-partners-integration-checklist]] — 2026-09-15 Adyen partner build checklist for multi-merchant-account support, channel-specific required flows, optional OAuth/Management API, security and customer go-live conditions; checklist completion is not approval or payment proof.


- [[source-adyen-docs-partners]] — 2026-09-15 Adyen partner application, portal and integration-resource overview.

## Related

- [[adyen-online-payments]]
- [[adyen]]

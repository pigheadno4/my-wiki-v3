---
title: "Adyen Capital getting-started roadmap"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/get-started"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/get-started/2026-12-27.md"
  - "adyen/docs/capital/get-started/2026-09-15.md"
tags: [adyen, capital, platforms, integration, test-live]
---

## Overview

The December 27 guide takes platforms from designing an Adyen Capital integration through live setup. The platform must have an Adyen for Platforms integration that supports Capital, and its user must operate in a supported country or region. Contact Adyen sales to register interest. The guide links to the Capital region list without enumerating jurisdictions (lines 19–29).

## Key takeaways

Work with your Adyen contact to plan regulatory compliance, required user capabilities and the choice between UI components and a custom API-only interface. Start building with a test account and credentials. The component route provides a standard user flow and separate integration steps (lines 42–62).

For API-only integration, get capital offers, configure a grant and show the Terms of Service. After configuration, the user must accept the terms for each loan or advance. Adyen pays out funds after acceptance and approval. The guide then covers retrieving grant details and managing disbursements (lines 64–70).

After API integration, the platform is responsible for testing in Adyen’s test environment. It can create a test offer for any of its own account holders to run the integration end to end. Test configuration does not carry over automatically. Recreate it in live, test there after configuration and follow the go-live checklist (lines 74–86).

> [!info] Documentation changes
> The 2026-09-15 guide required an Adyen for Platforms integration and linked to a local region anchor (lines 27–29). The 2026-12-27 guide explicitly requires an integration that supports Capital and directs readers to the Capital page for supported regions (lines 27–29). The user’s regional restriction and sales contact step remain. For API-only integration, the 2026-09-15 guide listed getting grant offers, showing terms and disbursing a grant (lines 64–70). The 2026-12-27 guide lists getting capital offers, configuring a grant and then showing terms. It specifies user acceptance for each loan or advance after configuration and Adyen payout after acceptance and approval (lines 64–70). Both retain grant details and disbursement management, along with separate component and API-only paths (2026-09-15 and 2026-12-27, lines 42–70 in each). The 2026-12-27 guide adds the option for the platform to create a test offer for any of its own account holders for end-to-end testing. Testing responsibility, separate live setup and live retesting remain unchanged (2026-09-15 lines 74–86 and 2026-12-27 lines 74–86). Neither capture establishes when operational requirements took effect.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Capital getting-started guide was last modified 2022-10-26 and captured 2026-09-15. It gives a platform integration roadmap from scoping and design through build, test, and separate live setup. It is process guidance, not evidence of current product eligibility, a financing offer, accepted terms, grant execution, or funds received.

### Key takeaways · 2026-09-15

- The stated prerequisites are an **Adyen for Platforms** integration, a user operating in a supported Capital country/region, and contacting Adyen sales to register interest. The page links a supported-region anchor but does not itself list jurisdictions or account-specific eligibility criteria. Its dated requirements are not confirmation that a particular platform or user is currently eligible.
- During scope and design, the Adyen contact works with the platform on Capital-related financial-regulation compliance, required account-holder capabilities, and integration choice. The two named paths are Adyen UI components or a custom API-only interface using Capital API/library. This is a design choice, not a grant or compliance approval.
- For components, the page routes to the UI component guide and integration steps. For API-only work, it names distinct steps: get grant offers, show Terms of Service, disburse a grant, get grant details, and manage disbursements. These are linked lifecycle guides, not evidence that any one step occurred. Test-account credentials permit building in the test environment; they do not imply live access.
- The platform is responsible for testing what it builds in Adyen's test environment. Adyen recommends testing again after live configuration. Test setup is **not replicated** to the live account: the platform must recreate configuration and test in live, then follow the go-live checklist. Passing test checks or completing configuration does not prove a live offer, approved user, accepted contract, grant payout, bank receipt, or repayment.
- This page is a navigation/sequence source. Concrete capability states, regional product availability, credential roles, offer terms and grant-event outcomes belong to the linked dedicated sources and actual account evidence.

### Detail locators · 2026-09-15

- `## Requirements`: Platforms prerequisite, supported-region link, sales contact.
- `## How it works`: scope/design, build, test and live setup sequence.
- `## 1. Scope and design your implementation`: Adyen contact, compliance, capabilities and component/API-only paths.
- `## 2. Build your integration`: component routes and API-only offer/terms/disbursement/detail-management links.
- `## 3. Test your integration` / `## 4. Configure your live account`: test responsibility, nonreplicated setup and live retest.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept and dated product-region route.
- [[adyen-platforms]] — parent Platforms context.
- [[source-adyen-docs-capital-integration-checklist]] — detailed setup and go-live checks.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/get-started/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/get-started/2026-09-15|Adyen Capital get started (last modified 2022-10-26; fetched 2026-09-15)]]

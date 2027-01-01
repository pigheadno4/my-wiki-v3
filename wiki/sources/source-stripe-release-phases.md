---
title: "Stripe — Product release phases"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/release-phases"
raw_files:
  - "stripe-release-phases-2026-12-29.md"
  - "stripe-release-phases-2026-11-07.md"
tags: [stripe, api-operations]
---

## December 29, 2026 · Product release phases

Use a Stripe feature’s release phase to decide how to get access, what integration changes to expect and whom to contact for support. Specific terms apply to both private and public previews.

- Private preview requires an invitation for a selected account. Public preview and GA allow Stripe account holders to opt in to most features, but some require an access request. Both previews are incomplete and can introduce breaking changes. GA is expected to be feature-complete without breaking changes.
- Frontier APIs and Stripe CLI features in rapidly changing areas allow opt-in until Stripe closes enrollment, if it does. Core functionality has limited extensibility and interoperability. Frontier APIs carry greater breaking-change risk and new features may require integration updates. Contact the product team for Frontier and private preview, and Stripe support for public preview and GA.

On November 7, 2026, Stripe described API version upgrades as handling any future GA changes and directed Frontier readers to Stripe docs and labeled API references (L19–23, L28–31). On December 29, 2026, it specified future breaking API changes for GA and directed Frontier readers to Stripe docs alone (L15–16). The access paths, stability expectations and support contacts remained consistent across phases (November 7 L15–31, December 29 L13–16).

Evidence — [[raw/stripe-release-phases-2026-12-29|Product release phases, December 29]] · L9 for preview terms and L11–16 for the release phase comparison.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Stripe classified features across the API, Dashboard and other product areas by access, completeness, compatibility risk, support and documentation.

## Key takeaways and detail locators

- **Private preview** was invitation-only for selected accounts. Users could expect incomplete functionality and breaking changes. The product team provided support and documentation, supplemented by Stripe documentation and support pages where applicable. (L15–18)
- **Frontier** covered APIs and CLI-based features in supported product areas involving rapidly changing domains. Stripe could close self-service access. Core functionality was available, with less interoperability and extensibility. Breaking changes were more likely than in other phases, and new features could require integration changes. The product team provided support. Stripe documentation and API references identified Frontier APIs. (L19–23)
- **Public preview** and **general availability (GA)** were open to Stripe account holders. Most features in both phases allowed self-service opt-in, although some could require an access request. Both used Stripe Support and documentation from Stripe docs and support pages. (L24–31)
- Public previews were incomplete and could undergo major additions or changes before release. Some breaking changes were expected. GA features were complete, with no breaking changes expected and future changes handled through API version upgrades. This was a stability expectation, not a guarantee. (L25–30)
- Specific terms applied to both private and public previews, formerly called “beta.” The guide did not detail those terms. (L33)

## Related

- [[stripe]]
- [[stripe-api-operations]]

## Raw Sources

- [[raw/stripe-release-phases-2026-12-29|December 29, 2026 · Product release phases]]

- [[raw/stripe-release-phases-2026-11-07|release-phases · 2026-11-07]]

---
title: "Stripe — Stripe.js versioning and support policy"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/stripejs-versioning"
raw_files:
  - "stripe-sdks-stripejs-versioning-2026-11-07.md"
tags: [stripe, sdks]
---

## Overview

The November 7, 2026 guide described Stripe.js evergreen updates, twice-yearly major releases, API version compatibility and migration from v3 to named versions. Stripe recommended upgrading while continuing to support v3.

## Key takeaways and detail locators

- Stripe delivered automatic non-breaking updates, including security fixes, across all versions. It backported some features that required integration changes to use. Major releases could introduce breaking changes affecting API requests or checkout layouts. (L9–37, L63–65)
- Script tags selected a named version through the URL. Starting with `@stripe/stripe-js@6.0.0`, each npm major used a fixed Stripe.js version. For example, 6.0.0 loaded `acacia`. Runtime backports did not include TypeScript types for older npm majors. `@stripe/react-stripe-js` used `@stripe/stripe-js` through its peer dependencies. (L41–61)
- Named Stripe.js versions automatically selected an associated API version and prohibited overrides. Stripe recommended keeping the server-side API on the same release train but allowed gradual upgrades without simultaneous client and server releases. (L67–71)
- Moving from v3 could break requests depending on the previous API version. For older accounts, Stripe recommended checking the account version and reviewing the changelog. Before moving to `acacia`, integrations could gradually adopt `2024-12-18.acacia` if appropriate. This optional step applied before migration. (L77–87)
- Preview changes could break integrations without appearing in the changelog. Named versions no longer allowed developers to append beta headers through `apiVersion`. Supported previews added the necessary headers automatically when the corresponding beta flag was set at initialization. For `acacia`, Stripe expressly documented this for `custom_checkout_beta` and `nz_bank_account_beta`. Users supplying headers for other previews were directed to their preview support contact. (L89–95)
- Stripe said it would maintain `js.stripe.com/v3` as an evergreen version and continue backporting features for the foreseeable future. V3 was not deprecated, although Stripe recommended upgrading for features whose breaking changes prevented backporting. (L51, L97–99)

## Related

- [[stripe]]
- [[stripe-sdks]]

## Raw Sources

- [[raw/stripe-sdks-stripejs-versioning-2026-11-07|sdks/stripejs-versioning · 2026-11-07]]

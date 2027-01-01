---
title: "Stripe — How SDK versioning works"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/versioning"
raw_files:
  - "stripe-sdks-versioning-2026-12-29.md"
  - "stripe-sdks-versioning-2026-11-07.md"
tags: [stripe, sdks]
---

## December 29, 2026 · How SDK versioning works

Choose a Stripe SDK major compatible with your runtime and select the package channel for the API features you need. The December 29, 2026 guide aligns the .NET 9 example with its support table and identifies `2026-12-16.preview` as the preview API version.

- Only the latest SDK major receives features and fixes. Check the language-specific retirement table before upgrading. Stripe warns that unsupported runtimes can break unexpectedly in any release without an explanation in the changelog.
- Public preview uses `beta` packages or `b` in Python. Private preview requires an invitation and uses `alpha` or `a` in Python. The SDK READMEs cover installation and preview headers in `Stripe-Version`.

On November 7, 2026, the .NET 9 STS example gave May 2026 end of life and September 2026 support removal, conflicting with the table. On December 29, 2026, the example matched the unchanged table’s November 2026 and March 2027 dates. The hypothetical LTS removal moved from September 2027 to March 2028 (both captures L162, L179). The PHP 7.3 and 7.2 end-of-life dates changed from November 2020 and December 2019 to December 2021 and November 2020 respectively. Both remained unsupported with September 2026 support removal and `v21.3.2` as the last compatible SDK (both L108–109). The listed preview API version changed from `2026-10-28.preview` to `2026-12-16.preview` without changing package suffixes or invitation requirements (both L198–202, L214–218).

Evidence — [[raw/stripe-sdks-versioning-2026-12-29|How SDK versioning works, December 29]] · L9–23 for SDK releases and migrations, L35–39 for runtime warnings, L91–109 for PHP, L160–180 for .NET and L196–218 for preview channels.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described Stripe’s SDK release and maintenance policy, language runtime retirement schedules, last compatible SDK versions, and package selection for public and private previews.

## Key takeaways and detail locators

- Major releases introduced breaking changes, minor releases added backward-compatible features, and patches delivered backward-compatible fixes. Only the latest major received features and fixes. Older majors remained available without further updates. The guide described the API version current at SDK release as the general request default, subject to client-specific exceptions and overrides. It linked to separate override instructions and repository wikis for migrations and version mappings (L9–31).
- The general policy marked runtimes deprecated at end of life and allowed one to two years of extended support, depending on the language. The following SDK major dropped support after that window. Earlier SDKs retained compatibility, but Stripe warned against continuing to use unsupported runtimes because unexpected breakage could occur in any release without an explanation in the changelog (L35–39).
- The captured tables distinguished supported, deprecated and unsupported runtimes. The tables left some last compatible SDK versions undetermined. Several older runtimes received longer transition windows or had retirement decisions that predated the policy (L53–63, L75–87, L124–135, L149–158, L176–184).
- Python 3.9+ had a one-year extension and annual March retirements. The table marked 3.9 deprecated and 3.10 supported, with removal scheduled for March 2027 and March 2028 respectively. Python 3.7 and 3.8 last matched `v14.4.1` (L43–63).
- Ruby 3.0+ had an 18-month extension and planned annual September retirements after the transition. Ruby 3.0–3.2 were deprecated with extended transition windows. Ruby 2.7 last matched `v19.6.2` (L65–87).
- PHP 7.4+ had no firm retirement policy or complete future schedule. The table listed no deprecation plans for 7.4 or 8.0–8.5. PHP 7.2 and 7.3 last matched `v21.3.2` (L89–112).
- Go 1.24+ had a one-year extension and planned retirements with each major API release after the transition. The table marked 1.24 deprecated and 1.25 supported. Go 1.22 and 1.23 last matched `v86.4.2` (L114–135).
- Node.js coverage applied to even-numbered LTS versions from 20 onward. The guide anticipated a change in retirement cadence following the October 2026 release schedule change while retaining the one-year extension. Node 20 was deprecated and Node 18 last matched `v22.6.2` (L137–158).
- The guide listed .NET Framework 4.6.2+ and .NET Core 8+. It allowed one year after end of life for even-numbered LTS releases and support only while active for odd-numbered STS releases. The table recorded transition exceptions and last compatible SDKs for older releases (L164–184). Java coverage included LTS versions 25, 21, 17, 11 and 8 (L186–194).

> [!warning] Contradiction
> The .NET 9 STS example gave May 2026 as end of life and September 2026 as support removal. The table marked .NET 9 supported, gave November 2026 and March 2027 respectively, and left the last compatible SDK undetermined. The guide did not reconcile these dates (L162, L179).

- Both preview channels used API versions distinct from general availability. The guide identified `2026-10-28.preview` at capture. Public preview packages used `beta` or Python’s `b` suffix. Private preview required an invitation and used `alpha` or Python’s `a` suffix. Installation and `Stripe-Version` header instructions were linked in SDK READMEs. Webhook versioning was a separate linked guide (L196–230).

## Related

- [[stripe]]
- [[stripe-sdks]]

## Raw Sources

- [[raw/stripe-sdks-versioning-2026-12-29|December 29, 2026 · How SDK versioning works]]

- [[raw/stripe-sdks-versioning-2026-11-07|sdks/versioning · 2026-11-07]]

---
title: "Adyen Android terminal app deployment using profiles"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/deploy-apps/profiles"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/profiles/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/profiles/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, app-deployment, profiles]
---

## Overview

Adyen’s 2026-12-27 guide describes automatic app deployment through Customer Area profiles on Android payment terminals in Terminal API or standalone integrations. Managing profiles in the Customer Area requires the Merchant POS Terminal Management Admin role (lines 15–35).

## Key takeaways

Under Devices > Terminal apps > Profiles, create a profile, define its conditions and save it. The editor includes merchant accounts alongside the stores, countries or regions and models listed in the introduction. Without conditions, the profile applies to all terminals in the company account. Two profiles cannot have identical conditions (lines 19, 64–89).

Only apps uploaded to the company account that have reached Ready appear for selection. Choose a version and add the app. You can edit conditions, change versions, remove or add apps and save changes (lines 91–120).

Matching terminals install profile apps at boarding. Already-boarded terminals install or uninstall apps immediately after receiving new profile settings. If the profile updates an installed app that is open, the app closes. Deploying apps through API calls or manually in the Customer Area overwrites apps installed on that terminal through a profile (lines 53–62).

> [!info] Documentation changes
> The 2026-09-15 guide said boarded terminals applied profiles immediately after a maintenance call (lines 55–59, 105). The 2026-12-27 guide ties installation or uninstallation to receipt of new profile settings and refers elsewhere for general configuration timing (lines 55–59). The former timing statement after Add app is absent (2026-09-15 lines 101–105, 2026-12-27 lines 101–105). This does not establish immediate receipt on Save or the elimination of maintenance calls. Both captures retain installation at boarding (line 57 in each). The 2026-09-15 warning describes deploying apps and certificates through API calls or manually in the Customer Area as overwriting profile-installed apps on that terminal (line 62). The 2026-12-27 warning describes the same consequence for app deployment through those channels (line 62). Neither establishes the effect of certificate-only deployment. The 2026-10-14 wiki summary overstated the closure warning by grouping removal with changes that may close software in use (line 22). The 2026-09-15 guide distinguishes possible uninstallation from closure when the profile updates an open installed app (lines 59–60). The 2026-12-27 guide preserves that distinction (lines 59–60).

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Android profile guide describes Customer Area rules for automatically installing uploaded app versions on matching Adyen Android payment terminals. The guide applies to Android terminal hardware in a Terminal API or standalone integration, with Merchant POS Terminal Management Admin role for Customer Area profile management. This concerns apps installed on payment terminals, not the merchant-phone Mobile SDK or the GitHub native Android checkout SDK. [[adyen]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- Upload apps to the company account first. A profile pairs applicability conditions with selected app versions; only uploaded apps in Ready status appear for selection. The detailed condition editor offers stores, countries/regions, models and merchants. The page's opening list names only stores, countries/regions and models; the detailed editor also names merchants.
- A profile with no conditions applies to all terminals in the company account. Two Android profiles cannot have exactly the same conditions. The example with S1E terminals in selected US stores illustrates a scoped rule; it does not imply that every model or region has the same app support.
- Profiles are terminal configuration. A not-yet-boarded terminal installs its matching profile apps when boarded. A boarded terminal implements profile changes after its maintenance call; apps can then be installed or uninstalled. Updating an installed app that is open closes that app. Selecting a new app version in a profile causes applicable terminals to install that version when the profile takes effect.
- The guide says deployment of apps and certificates using API calls or manually in Customer Area overwrites the apps installed on a terminal based on a profile. Do not treat profile selection alone as proof of current installed state, execution time, approval or payment behavior; check the actual terminal and the separate deployment guides.
- Customer Area profile management supports editing name, description and conditions; selecting Edit app version; removing an app; and adding apps, followed by Save. Because a matching boarded terminal reconciles profile changes after maintenance, removing or changing an app is an operational change that may uninstall or close software in use.

### Detail locators · 2026-09-15

- Purpose, example matching behavior and new-version rollout: pinned raw lines 15–25.
- Integration, role and Android hardware requirements: pinned raw lines 27–35.
- Boarding, maintenance, install/uninstall, open-app closure and API/manual overwrite: pinned raw lines 53–62.
- Duplicate-condition limit and scope selectors including company-wide default: pinned raw lines 64–89.
- Ready-state app selection, explicit version and profile application timing: pinned raw lines 91–105.
- Edit, version change, removal and Save controls: pinned raw lines 107–122.

### Related · 2026-09-15

- [[adyen-android-terminals]] — on-terminal app deployment and model hub.
- [[adyen-terminal-management]] — boarding and maintenance are physical-terminal management transitions.
- [[adyen-terminal-api]] — in-person payment messaging, distinct from profile configuration.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/profiles/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/profiles/2026-09-15|Adyen deploy using profiles guide, fetched 2026-09-15]]

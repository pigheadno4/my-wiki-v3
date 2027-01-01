---
title: "Stripe Terminal: Apps on Devices — Deploy Your App in the Dashboard"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/deploy-in-dashboard"
raw_files:
  - "stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-12-29.md"
  - "stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-deploy-dashboard-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, deploy, deploy-groups, progressive-deployment, dashboard]
---

## December 29, 2026 · Deploy your app in the Dashboard

Deploy a Stripe-approved Android app from the Dashboard to readers of the selected device type at assigned Terminal locations. Enable Apps on Devices for the account before managing deploy groups or deploying apps, and register readers at a Terminal location.

- Choose a newer app version, rollout plan, mandatory update configuration and kiosk app. Predefined progressive plans start at 0% and require manual advancement. Pausing leaves downloads and installations in progress running.
- Cross-account sharing requires contacting sales for compatibility and access. Create a sharing group in the organization’s Terminal app sharing settings. Only the owner account can upload versions.

> [!warning] Contradiction
> The earlier concept said the device reboots immediately to install every deployment. The guide specifies immediate delivery and download, with deployment governed by the mandatory update configuration. Immediate enforcement overrides that configuration for newly unboxed devices, devices missing a `device_asset` in the plan and devices offline or inactive for an extended period. Devices reboot automatically every 24 hours. A manual reboot checks for and applies updates immediately (lines 11, 73–76, 98–104).

On November 7, 2026, the guide said all readers at assigned locations received updates, although group creation already required choosing a device type (lines 17, 27–28). On December 29, 2026, it explicitly limited recipients to matching readers, added account enablement instructions and specified reader registration (lines 13–18, 26, 36–37). December also added the sharing group settings route while retaining sales access and owner-only uploads (November lines 139–147, December lines 148–158).

Evidence — [[raw/stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-12-29|Deploy your app in the Dashboard, December 29]] · Lines 13–37 cover account setup and reader selection, 59–108 cover deployment and update enforcement, 148–163 cover account sharing, and 183–206 cover progressive rollout.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · terminal/features/apps-on-devices/deploy-in-dashboard

The November 7, 2026 Dashboard guide described how to deploy approved Android apps to Terminal readers, configure mandatory updates, select a kiosk app, manage installed and archived versions, and roll out releases progressively within deploy groups.

> [!warning] Contradiction
> The earlier concept described an immediate installation reboot for every deployment. The November guide described immediate delivery and download, but tied deployment to the mandatory update configuration and specified exceptions requiring immediate enforcement. It also documented automatic reboots every 24 hours and manual reboots to check for and apply updates immediately (lines 11, 64–95).

- Deploy groups required a Terminal location with readers. All readers at an assigned location received that group's updates. One default group per device type could cover otherwise unassigned locations. For direct charges, platforms could select a connected account before adding its locations (lines 17–48).
- After Stripe approval, deployment could start from the deploy group, Software tab or app details page. Each workflow required a newer version, rollout plan, mandatory update configuration and preferred kiosk app. The reader launched the kiosk app at startup and after each transaction (lines 50–87).
- Updates were enforced immediately on newly unboxed devices, devices missing a `device_asset` in the deploy plan, and devices offline or inactive for an extended period. The guide gave no duration for that threshold. Even mandatory updates could fail. After three unsuccessful installation attempts, users could postpone the update to continue processing payments (lines 89–99).
- To restore an earlier build, the guide directed users to upload it with a higher version number and deploy it. Uninstalling did not permit a downgrade. Group removal required a rollout plan, mandatory update configuration and a kiosk app other than the one being removed (lines 101–112).
- Archiving hid an app or version from the deployment interface without uninstalling active copies. All versions had to be archived before the app. The app had to be unarchived before restoring a version (lines 114–137).
- Cross-account app sharing required contacting sales for compatibility and access. Only the owner account could upload versions. Other accounts could find and deploy the app by ID. The guide separately linked Organization Deployments for managing one deployment across organization accounts (lines 139–152).
- Stripe recommended promoting releases from internal Alpha locations to a small Beta group of real users and then to General after checking or resolving Beta issues (lines 154–170).
- Progressive plans used fixed, increasing percentages ending at 100%. Readers were selected randomly within the group, with each stage retaining earlier recipients. Predefined plans started at 0%. Advancement was manual, and new plans required a fresh selection of stages. Pausing stopped further distribution while downloads and installations already underway continued (lines 172–195).

See [[stripe-terminal-apps-on-devices]].

- [[stripe]]

## Summary

How to set up deploy groups, deploy approved APKs, and use progressive rollouts via the Stripe Dashboard.

## Key Details

**Deployment behavior**: app is sent immediately after deploy action; device reboots to install. Devices auto-reboot every 24h to apply updates. Manual reboot triggers immediate update check.

**Deploy groups**: group readers by Location. One default deploy group per device type (auto-catches unassigned locations). Platforms with direct charges can add Connected Account locations to their deploy groups.

**Three deploy entry points** (all require approved app version):
1. Deploy group details page → Deploy → New deployment
2. Software tab → select apps → Deploy
3. App details page → Deploy version

Rules: cannot deploy an older version (must always be newer than current). Failed install after 3 attempts → user can postpone to maintain payments.

**Share apps across accounts** (contact sales): one owner account manages uploads; other accounts find and deploy by app ID. Avoids package name conflicts and duplicate reviews.

**Deploy group best practices** (Alpha → Beta → General):
- **Alpha**: internal devkits/internal production devices
- **Beta**: small sample of real user locations
- **General**: all remaining (use default deploy group to avoid manual assignment)

**Progressive deployments**: staged percentage rollout within a deploy group. Predefined or custom plan. Percentages are fixed after plan creation. Predefined plans start at 0% — must manually advance. Pausing stops further rollout but doesn't interrupt in-progress downloads/installs. Stages don't auto-advance and don't persist between plans.

## Raw Sources

- [[raw/stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-12-29|December 29, 2026 · Deploy your app in the Dashboard]]

- [[raw/stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-11-07|terminal/features/apps-on-devices/deploy-in-dashboard · 2026-11-07]]

- [[stripe-terminal-apps-on-devices-deploy-dashboard-2025]] — verbatim webpage content

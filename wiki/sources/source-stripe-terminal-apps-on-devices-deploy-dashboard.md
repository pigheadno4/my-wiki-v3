---
title: "Stripe Terminal: Apps on Devices — Deploy Your App in the Dashboard"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/deploy-in-dashboard"
raw_files:
  - "stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-deploy-dashboard-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, deploy, deploy-groups, progressive-deployment, dashboard]
date_updated: 2026-12-22
---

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

- [[raw/stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-11-07|terminal/features/apps-on-devices/deploy-in-dashboard · 2026-11-07]]

- [[stripe-terminal-apps-on-devices-deploy-dashboard-2025]] — verbatim webpage content

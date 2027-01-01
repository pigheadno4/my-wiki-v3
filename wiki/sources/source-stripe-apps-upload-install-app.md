---
title: "Stripe — Upload and install your Stripe App"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/upload-install-app"
raw_files:
  - "stripe-stripe-apps-upload-install-app-2026-12-29.md"
  - "stripe-stripe-apps-upload-install-app-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Upload and install your Stripe App

Upload and install a Stripe App to make it available to your account’s team members. After an app ID change, uploads must submit the current `public_id`.

- With apps plugin 1.29.0 or later, `stripe apps update-public-id` updates the manifest in the current directory. A Dashboard ID change leaves local copies unchanged until the plugin replaces the old ID during upload or you run the command with the new ID. If a client submits the old ID, set `id` in `stripe-app.json` or `stripe-app.yaml` to the ID in the error and retry.
- For versioned custom objects after an ID change, use apps plugin 1.25.0 or later. Earlier versions can fail only under this guard when an existing group uses an earlier ID. Run `stripe plugin upgrade apps` and retry. Existing definitions and version history continue.

November 7, 2026 ended the installation guidance with live removal and related links (L70–83). December 29, 2026 adds ID-change upload and recovery instructions (L80–92) and changes the Installed Apps link from `/settings/apps/` to `/apps/installed/` (both L74). Account selection, sandbox testing, live installation and removal before Marketplace publication remain unchanged (both L19–72, L75–78).

Evidence — [[raw/stripe-stripe-apps-upload-install-app-2026-12-29|Upload and install your Stripe App, December 29]] · Upload your app L21–53, Install in live mode L55–78, Uploading after an ID change L80–92

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how developers uploaded and installed apps for their Stripe account’s team members, tested private and public apps in eligible environments, and switched from a live installation to Marketplace publication.

## Key takeaways and detail locators

- The app ID had to be globally unique. Developers ran `stripe login` for the intended account, then `stripe apps upload` from the project root. Stripe validated the manifest before sandbox installation (L19–36).
- For private apps, developers logged in to the sandbox where they wanted to test. Before live installation, they had to log in to the live account and upload the app again (L23–25, L38–45).
- Public apps intended for live publication required a live-account login. General sandbox testing required a manifest update before upload. The guide directed developers who uploaded from a live account to complete general sandbox setup and follow the linked installation instructions. Uploads from a supported sandbox or test-only account allowed external testing only on other sandbox or test-only accounts (L26–28, L47).
- For private sandbox installation and live installation, developers selected the app under **Created apps**, chose **Install** or **Change version** on **Versions**, selected a version and confirmed the action. On **Details**, they checked **Version installed in this sandbox** or **Version installed in this account**, respectively (L38–43, L59–62).
- Sandbox installation gave team members with access to that sandbox access to the app. The app could store secrets there, and developers could access its signing secret to connect a backend (L49–53).
- Access to real customer data required live installation. Any team member on the account could then access the app in the live Dashboard. The app could store secrets in live mode, and its signing secret remained available (L19, L55–68).
- Switching from live installation to Marketplace publication required uninstalling the live app first. From **Installed Apps**, developers opened **View app details**, selected **Uninstall app** and confirmed **Uninstall** (L70–78).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-upload-install-app-2026-12-29|December 29, 2026 · Upload and install your Stripe App]]

- [[raw/stripe-stripe-apps-upload-install-app-2026-11-07|stripe-apps/upload-install-app · 2026-11-07]]

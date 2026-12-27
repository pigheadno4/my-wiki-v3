---
title: "Stripe — Upload and install your Stripe App"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/upload-install-app"
raw_files:
  - "stripe-stripe-apps-upload-install-app-2026-11-07.md"
tags: [stripe, apps]
---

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

- [[raw/stripe-stripe-apps-upload-install-app-2026-11-07|stripe-apps/upload-install-app · 2026-11-07]]

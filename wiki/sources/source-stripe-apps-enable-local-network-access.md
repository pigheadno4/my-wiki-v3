---
title: "Stripe — Enable local network access for app preview"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/enable-local-network-access"
raw_files:
  - "stripe-stripe-apps-enable-local-network-access-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide explained why Dashboard previews needed local network access to download static assets from the local HTTP server started by `stripe apps start`. It covered browser permissions and a separate macOS access check.

## Key takeaways and detail locators

- The guide described local network restrictions as protection against tracking and attacks on local devices. It identified Chrome 142 as the first Chrome version to prompt for explicit local network permission. (L11–13)
- After running `stripe apps start`, developers were directed to grant the Stripe Dashboard local network access on the enable preview page so the browser could fetch JavaScript bundles from the local server. (L17–26)
- For blocked access in Chrome, the guide directed developers to open the Dashboard’s **Site settings**, set **Local network** to **Allow**, and refresh the Dashboard. It also listed `chrome://settings/content/localNetworkAccess` for inspecting and adjusting permissions. (L30–43)
- On macOS, the guide called for checking that Chrome or Firefox was listed and enabled under **System Settings → Privacy & Security → Local Network**. It identified a possible macOS bug if Chrome still failed despite apparently granted permission and referred readers to the Terminal network requirements for troubleshooting. Firefox permission instructions were linked separately in Mozilla’s documentation. (L45–58)
- The guide noted that browser extensions could interfere with local requests. Its suggestion to try a private or incognito window, where most extensions were disabled by default, specifically concerned connecting to a reader. (L60–62)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-enable-local-network-access-2026-11-07|stripe-apps/enable-local-network-access · 2026-11-07]]

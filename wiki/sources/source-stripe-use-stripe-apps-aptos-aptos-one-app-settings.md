---
title: "Stripe — App settings and navigation for Aptos One"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/aptos/aptos-one/app-settings"
raw_files:
  - "stripe-use-stripe-apps-aptos-aptos-one-app-settings-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide covered how operators could manage Stripe Terminal settings, reset credentials, inspect payment logs and troubleshoot reader connections and linked refunds after configuring the Stripe app for Aptos One (Payment Sidecar). L7–L9, L48–L54, L64–L79

## Key takeaways and detail locators

- **Reader configuration.** The Terminal screen let operators switch between a physical reader and a simulated reader for testing without hardware. The Terminal ID identified the physical reader in the Stripe Dashboard. Physical reader mode required the reader’s Stripe Location ID. L24–L36
- **Key reset.** Settings > Reset Keys cleared both the publishable key and the restricted key from the device. Operators had to re-enter both keys the next time the app launched. L48–L50
- **Payment logs.** The app recorded all payment activity locally in `payment-results.txt`. Operators could use Settings > View Logs or open the file directly. On Android, the file was in Downloads. The device automatically removed older entries after the configured retention period in days. L45–L46, L54–L62
- **Reader connection failures.** The guide advised checking that the reader and the device running Aptos One SSA shared the same Wi-Fi network, restarting the reader and confirming its connection before retrying. It also advised checking reader registration in the Stripe Dashboard and the Terminal ID entered in the app. L66–L72
- **Linked refund timeouts.** Refund Polling Timeout controlled how many seconds the app waited for linked refund updates. If linked refunds timed out, the guide recommended increasing the value based on typical refund processing time. L44, L74–L79

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-aptos-aptos-one-app-settings-2026-11-07|use-stripe-apps/aptos/aptos-one/app-settings · 2026-11-07]]

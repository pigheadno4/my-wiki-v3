---
title: "Stripe — Configure the app for Oracle Simphony"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/simphony/configuration"
raw_files:
  - "stripe-use-stripe-apps-oracle-simphony-configuration-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide covered post-installation configuration of the Stripe app for Oracle Simphony with Stripe Terminal, including connector settings, Pay at Table deployment, payment verification and troubleshooting.

## Key takeaways and detail locators

- A Simphony administrator selected the enterprise and edited the SPI payment driver in the Enterprise Management Console. The default **Primary Host** was `https://localhost:8443/`. If the app was installed on the CAP server running SPI, the guide directed the administrator to use the CAP server’s IP address in both `application.yaml` and **Primary Host**. L9–L20
- In `application.yaml`, `127.0.0.1` limited connections to the local machine. Pay at Table required setting `server.address` to the machine’s LAN IP so the reader could reach the connector. The guide also documented the HTTPS port, TLS keystore, request timeout and logging settings. L24–L49
- On first launch, Pay at Table required the **Oracle Site ID** used in merchant management and a **Base URL** using HTTPS, the server’s configured LAN IP, port `8443` and path `/api/v1/`. Restarting the reader applied the installation immediately and launched the app automatically. The guide directed operators to verify the deployed app version under **Terminal** > **Readers** in the Stripe Dashboard. L53–L60
- Employees logged in on the reader with an employee number or card, refreshed the check list, selected a check, tapped **Checkout** and tapped a payment card. The reader displayed **Approved** on completion. The separate verification step was to confirm **Succeeded** under **Transactions** in the Stripe Dashboard. L64–L75
- Specifically for an unreachable Pay at Table dashboard, the guide instructed operators to confirm the connector was running, check the LAN IP, use HTTPS and accept the browser certificate warning. L81
- For an offline reader, the guide recommended a restart and checks of the shared Wi-Fi network and location assignment. For an app that failed to launch, it recommended restarting the reader and checking the deploy group’s location. For a missing transaction, it directed operators to verify the Stripe account and match the reader IDs across both dashboards. L82–L84

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-simphony-configuration-2026-11-07|use-stripe-apps/oracle/simphony/configuration · 2026-11-07]]

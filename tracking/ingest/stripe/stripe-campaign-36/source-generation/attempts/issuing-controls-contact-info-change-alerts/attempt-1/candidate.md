---
title: "Stripe Issuing — Cardholder phone number change alerts"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/contact-info-change-alerts"
raw_files:
  - "stripe-issuing-controls-contact-info-change-alerts-2026-11-07.md"
tags: [stripe, issuing, cardholders, fraud-controls, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide documents a Dashboard setting that alerts cardholders when their phone number changes. Collect Cardholder phone numbers before enabling the feature. Stripe sends the message to the **previous** number and includes the last four digits of the card, the last four digits of the new number, and the Issuing business name. This helps cardholders detect unauthorized changes. See [[stripe-issuing#Cardholders and cards]] and the separate [[source-stripe-api-issuing-cardholders-update#Authorization and contact changes|Cardholder Update reference]] for the contact field (raw lines 5–22).

## Delivery and opt-out

Delivery is scoped to GB or US phone numbers and cardholders physically in those countries. The guide says attempts outside either scope will not be delivered. The alerts share an opt-out with [[source-stripe-issuing-controls-fraud-challenges|fraud challenge SMS]]. A cardholder’s STOP reply to either type opts them out of both. The capture leaves retries, delivery confirmation, and opt-in recovery unspecified (raw lines 13–24).

## Dashboard and Connect scope

Enable the setting in **Settings** > **Issuing** in the Dashboard. For Connect Issuing it applies at the platform level to all cardholders across all connected accounts. Connected accounts have no independent setting (raw lines 26–32).

## Raw Sources

- [[raw/stripe-issuing-controls-contact-info-change-alerts-2026-11-07|November 7, 2026 capture]]

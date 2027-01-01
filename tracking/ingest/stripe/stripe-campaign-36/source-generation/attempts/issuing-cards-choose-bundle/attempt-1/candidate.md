---
title: "Stripe Issuing standard and custom physical bundles"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/choose-bundle"
raw_files:
  - "stripe-issuing-cards-choose-bundle-2026-11-07.md"
tags: [stripe, issuing, physical-cards, personalization]
---

## Overview

The November 2026 [[stripe|Stripe]] guide defines a physical bundle as the card, the carrier to which it is attached, and the envelope. Bulk orders of multiple cards shipped to a single destination exclude carriers (raw lines 7–9). See [[stripe-issuing#Physical cards and personalization|physical-card personalization]].

## Standard and custom choices

A standard bundle uses a black or white plastic card, a white trifold carrier with black text and a white envelope. Stripe pre-manufactures and manages standard bundles. Start in the Issuing Dashboard Designs tab, upload a logo and add carrier text. You can make multiple designs with different logos and text (raw lines 11–21 and 47–53).

A custom bundle requires working with the account executive and placing a manufacturing order before the bundle appears in the Dashboard. Options include plastic, recycled plastic or metal cards, custom bifold or trifold carriers or a standard white trifold, and a plain white or exterior-branded envelope. The manufactured artwork is fixed after production. A later personalization step can add a black or white card logo (raw lines 29–39).

## Personalization and fulfillment

After manufacturing and quality control, cards are shipped in bulk to a personalization site and stored there. Personalization applies cardholder details to the card and the shipping address to the carrier. Some bundles support an additional card logo. Carrier activation text is limited to standard carriers. The guide distinguishes the pre-manufactured standard path starting at step 5 of its diagram from custom production following steps 1–7 (raw lines 47–56).

The separate [[source-stripe-api-issuing-physical-bundles-object#Availability and fulfillment|Physical Bundle]] and [[source-stripe-api-issuing-personalization-designs-object#Status and fulfillment|Personalization Design]] references cover their own availability, review and fulfillment states.

## Raw Sources

- [[raw/stripe-issuing-cards-choose-bundle-2026-11-07|November 7, 2026 capture]]

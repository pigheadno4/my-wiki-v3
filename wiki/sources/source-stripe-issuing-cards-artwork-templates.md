---
title: "Stripe Issuing artwork templates and print specifications"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/artwork-templates"
raw_files:
  - "stripe-issuing-cards-artwork-templates-2026-11-07.md"
tags: [stripe, issuing, physical-cards, artwork]
---

## Overview

[[stripe|Stripe]] provides Adobe Illustrator templates for Issuing cards, carriers and envelopes. The November 2026 guide gives print preparation specifications for cards and carriers and offers help reviewing or updating a template. It names envelope templates without giving envelope specifications (raw lines 7–9). See [[stripe-issuing#Physical cards and personalization|physical cards and personalization]].

## Card artwork

A finished card measures 85.6 × 53.98 mm. Artwork must be at least 87.6 × 55.98 mm with 1 mm of bleed on each side. Keep logos and text 2 mm from the edge and at least 2 mm from non-printed elements such as chips and magnetic stripes. The stated minimum line thickness is 0.08 mm or 0.25 pt. Minimum type sizes are 4.5 pt for sans serif and 5 pt for serif. Use vector artwork for logos and type and include the fonts. Include linked images in CMYK, grayscale, multichannel or duotone. The guide recommends at least 350 ppi for raster images (raw lines 12–31).

## Carrier artwork and print recommendations

Include 1/8 inch bleed on each side for carriers. Use artwork at least 300 dpi and include placed, linked or embedded images. Stripe recommends PMS color references and asks for color mode in Illustrator or an accompanying Color Matching File. The guide excludes thermographic, high-gloss, coated and varnish finishes for the referenced paper and describes carriers as suitable for laser printing (raw lines 32–34).

The dated guide cautions about large light areas, dark gradients, cutting variation on borders, and scratch visibility on some matte cards. It recommends solid black, a percentage of black or a PMS gray instead of CMYK builds for black or gray. It lists PMS 428 as light gray and PMS 430 for both medium and dark gray (raw lines 35–40). For the related design workflow and separate API logo input, see [[raw/stripe-issuing-cards-physical-create-design-2026-11-07|physical card design guide]] and [[source-stripe-api-issuing-personalization-designs-object|Personalization Design API object]].

## Raw Sources

- [[raw/stripe-issuing-cards-artwork-templates-2026-11-07|November 7, 2026 capture]]

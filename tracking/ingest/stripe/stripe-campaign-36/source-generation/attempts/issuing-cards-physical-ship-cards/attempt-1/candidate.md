---
title: "Stripe Issuing physical card shipping and bulk fulfillment"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/physical/ship-cards"
raw_files:
  - "stripe-issuing-cards-physical-ship-cards-2026-11-07.md"
tags: [stripe, issuing, physical-cards, shipping]
---

## Overview

The November 2026 [[stripe|Stripe]] guide describes shipping an individual card on a carrier in an addressed envelope, or combining bulk cards into boxes without carriers or envelopes. Bulk grouping uses the same shipping address, shipment recipient name and issuance day. Cards are batched to the printer at 06:00 UTC the next day. Where tracked, the guide says tracking appears in the Dashboard 24 hours after card creation. Associated card fees are deducted from the Stripe balance after shipment (raw lines 9–24). See [[stripe-issuing#Physical cards and personalization|physical cards]].

## Services, addresses and destinations

The tables distinguish service, tracking, signatures, estimated arrival and pricing. For US-origin shipments, untracked service is available only to the US and Canada, and no signature is the default. Some services support paid signature delivery. For individual shipments to the EU or UK, the guide says the Cardholder phone is supplied to the carrier if a shipping phone is omitted. Both the UK-merchant GBP and EU-merchant EUR sections describe UK-origin shipments. Keep the table values and carrier or customs qualifications under their dated headings (raw lines 26–86).

The guide requires a state, province or region field for the countries listed at raw line 96 and USPS for APO/FPO/PO Box shipments. It recommends a local phone for Express/Priority and requires an EORI reference for bulk shipments to the UK or EU. Its business-address advice uses an address line. The [[source-stripe-api-issuing-cards-create#July 2026 Dahlia Issuing shipping business name|Dahlia business-name field]] and [[source-stripe-issuing-cards-physical-address-validation|address-validation modes]] are separate. The country exclusion list applies to fiat-funded Issuing; stablecoin-backed programs use their own approved markets (raw lines 88–216).

## Submission cutoff and bulk tracking

Change the shipping service or address through the Dashboard or [[source-stripe-api-issuing-cards-update#Field locators|Card Update]] only until printer submission. Card cancellation makes the card unusable, but if it was already submitted to the vendor, it is still billed and shipped. See the [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation|dated submitted status addition]] for the separate API enum (raw lines 218–222).

Set `shipping.type=bulk` at Card Create. Stripe calls for supply-chain PCI verification and applicable recipient certification, with a narrow exception discussed with the account team. The guide gives no total quantity cap and a maximum of 2,000 cards per box. Pricing and tracking are per box. Stripe updates the relevant Card's tracking number after each box ships; `issuing_card.updated` provides notification when tracking is assigned (raw lines 224–243).

## Raw Sources

- [[raw/stripe-issuing-cards-physical-ship-cards-2026-11-07|November 7, 2026 capture]]

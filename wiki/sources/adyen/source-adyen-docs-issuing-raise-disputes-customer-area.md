---
title: "Adyen · Raise and manage disputes in your Customer Area"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/raise-disputes/customer-area"
raw_files:
  - "adyen/docs/issuing/raise-disputes/customer-area/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

Adyen’s December 27, 2026 Issuing guide explains how you can raise individual payment disputes on behalf of your cardholders in the Customer Area and track them until the card scheme resolves them. This route is designed for card partners handling low dispute volumes or wishing to proceed without a Raise disputes API integration (lines 15–24).

## Key takeaways

You need an Issuing integration and both Customer Area roles, Manage issuing disputes and Balance platform base role. You can dispute only a payment Adyen has captured and must act within the deadline for the selected dispute reason (lines 32–38).

Start under Financial products > Issuing disputes > Create dispute and select the captured payment, or go to Balances > Transfers, select the captured payment and choose Create dispute in the transfer details panel (lines 52–64, 92–110).

The disputed amount defaults to the total captured amount and cannot exceed it. After reauthorization or partial capture, that total can be less than what the cardholder paid. The reason determines the questionnaire, and the description is your reference of up to 50 characters (lines 66–72).

Select Continue to create a draft, answer the reason-specific questions and add supporting information. The Customer Area accepts JPEG, TIFF and PDF files up to 2 MB each with filenames of 4–17 characters including the extension. You do not select an attachment type in this channel (lines 74–84).

Save and exit preserves your answers in a draft. To resume, open the draft under Issuing disputes, select Edit dispute draft and finish the questions. Review your answers and select Initiate dispute. Adyen then sets the status to submitted and sends the dispute to the card scheme. You can delete only a draft. Once Adyen sends the dispute to the scheme, you can no longer close it through this flow (lines 45–50, 86–90, 112–134).

Follow the read-only timeline on the dispute details page without webhooks. For status changes in your own system, subscribe to both Dispute and Transfer webhooks. The guide identifies balancePlatform.dispute.created at draft creation and balancePlatform.dispute.updated for tracking. A draft requires your action to advance. For other statuses, the guide says you can add supporting information (lines 35–38, 44–48, 136–150).

> [!info] Scope and limitations
> The December 27 guide distinguishes individual Customer Area disputes raised on behalf of cardholders from cardholder initiation in your own app or website, which uses the Raise disputes API, and batch submission, which uses a ZIP upload in the Customer Area (lines 19–24).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/raise-disputes/customer-area/2026-12-27|December 27, 2026 snapshot]]

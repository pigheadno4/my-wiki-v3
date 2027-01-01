---
title: "Stripe Disputes"
type: concept
category: technology
tags: [stripe, stripe-disputes]
---

## Overview

Stripe facilitates card disputes by debiting the disputed amount, forwarding the business’s response and applying the card issuer’s initial decision. See [[source-stripe-disputes-how-disputes-work#December 29, 2026 · How disputes work|How disputes work]].

Stripe groups payment method dispute codes by the type of claim and the evidence a business can use to challenge it. See [[source-stripe-disputes-categories#December 29, 2026 · Dispute reason code categories|Dispute reason code categories]].

Stripe Smart Disputes prepares evidence for eligible card disputes. Check the packet and supply any changes before submission.

> [!warning] Contradiction
> The December 29 [[source-stripe-disputes-prevention#December 29, 2026 · Dispute prevention|prevention guide]] describes automatic submission before the deadline. The [[source-stripe-disputes-use-smart-disputes#December 29, 2026 · Use Smart Disputes|usage guide]] says auto-respond can submit a qualifying packet **before** the deadline. The same day’s [[source-stripe-smart-disputes#December 29, 2026 · Smart Disputes|overview]], [[source-stripe-smart-disputes-auto-respond#December 29, 2026 · Configure auto-respond settings for Smart Disputes|auto-respond settings guide]] and [[source-stripe-smart-disputes-setup#December 29, 2026 · Set up and configure Smart Disputes|setup guide]] describe sending an available response **at** the deadline. The overview requires auto-respond to be enabled and excludes disputes already answered or accepted. For **Needs evidence**, add evidence to meet the threshold. Check the Dashboard early and avoid relying on a final editing window. When the submission method permits manual evidence, submit your own response before the deadline if no packet is available. With auto-respond off, you can also send an available packet yourself. For `2026-10-28.endive`, check [[source-stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes#December 29, 2026 · Adds the ability to specify the intended submission method for Disputes|`intended_submission_method`]] first. With `manual` you submit the evidence. With `prefer_manual` you submit it if you provide evidence, otherwise Smart Disputes responds. With `prefer_smart_disputes`, Smart Disputes responds if it detects Stripe evidence and you submit manually otherwise. With `smart_disputes`, it responds if it detects Stripe evidence and you cannot submit manually. The property is null without access. If the saved or requested method is `smart_disputes` and `submit=true`, Stripe [[source-stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation#December 29, 2026 · Adds validation for Smart Disputes availability when submitting a dispute|checks availability including new evidence]]. HTTP 400 `smart_disputes_not_available` leaves the evidence and intended method unchanged. To see how the original chargeback was actually handled, read [[source-stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes#December 29, 2026 · Adds the evidence submission method property to Disputes|`evidence_details.submission_method`]] (`manual`, `smart_disputes` or `not_submitted`).

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object#December 29, 2026 · Adds appeal method to the Dispute object|Adds appeal method to the Dispute object]] — Stripe API `2026-12-16.endive` release note on reading the appeal stage and submission method separately from the original chargeback response on a Dispute.

- [[source-stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes#December 29, 2026 · Adds the ability to specify the intended submission method for Disputes|Adds the ability to specify the intended submission method for Disputes]] — Stripe `2026-10-28.endive` API release note on setting `intended_submission_method` when updating a dispute and choosing when manual submission applies.
- [[source-stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions#December 29, 2026 · Adds support for submitting evidence to appeal dispute decisions|Adds support for submitting evidence to appeal dispute decisions]] — Stripe API `2026-10-28.endive` release note on staging and submitting appeal evidence through Dispute updates for eligible cases.
- [[source-stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes#December 29, 2026 · Adds the evidence submission method property to Disputes|Adds the evidence submission method property to Disputes]] — Stripe API `2026-10-28.endive` release note on reading the original chargeback’s evidence submission method from Dispute objects and dispute webhooks.
- [[source-stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation#December 29, 2026 · Adds validation for Smart Disputes availability when submitting a dispute|Adds validation for Smart Disputes availability when submitting a dispute]] — Stripe API `2026-10-28.endive` release note on submission-only Smart Disputes availability validation and HTTP 400 handling when updating a dispute.

- [[source-stripe-disputes-responding#December 29, 2026 · Mastercard compliance disputes|Mastercard compliance disputes]] — Stripe’s Mastercard compliance disputes API guide covers identifying a case on the Dispute object, closing it irreversibly or acknowledging the network fee when submitting evidence.
- [[source-stripe-disputes-prevention#December 29, 2026 · Dispute prevention|Dispute prevention]] — Stripe dispute prevention guide covering Visa and Mastercard deflection routes, eligible Order Insights blocking and automatic refunds through Radar.
- [[source-stripe-smart-disputes-auto-respond#December 29, 2026 · Configure auto-respond settings for Smart Disputes|Configure auto-respond settings for Smart Disputes]] — Stripe Smart Disputes configuration guide for account auto-respond settings, Connect platform defaults, connected account overrides and Express per-dispute choices.

- [[source-stripe-disputes-api#December 29, 2026 · The Dispute object|The Dispute object]] — Stripe Dispute object REST reference for interpreting balance transactions, `livemode`, evidence submission intent and case status.

- [[source-stripe-disputes-evidence-library#December 29, 2026 · Manage your evidence library|Manage your evidence library]] — Stripe Dashboard evidence library guide for saving reusable dispute policies, including the 5 MB file limit, the 10-policy limit under Other and when Smart Disputes can use them.
- [[source-stripe-disputes-use-smart-disputes#December 29, 2026 · Use Smart Disputes|Use Smart Disputes]] — Stripe Dashboard guide to meeting the evidence-strength threshold for Smart Disputes, choosing a manual response and checking evidence before irreversible submission.

- [[source-stripe-connect-disputes#December 29, 2026 · Disputes on Connect platforms|Disputes on Connect platforms]] — Stripe Connect dispute guide covering which account to use for API responses, how platforms return direct-charge application fees and when to reverse transfers.
- [[source-stripe-disputes-api#December 29, 2026 · Use the API to respond to disputes|Use the API to respond to disputes]] — Stripe dispute response API guide for selecting the correct dispute and attaching file evidence, including when an agent may send a final response.
- [[source-stripe-disputes-responding#December 29, 2026 · Respond to disputes|Respond to disputes]] — Stripe Dashboard guide for accepting a dispute irreversibly or sending one initial evidence response by the case deadline.

- [[source-stripe-disputes-arbitration#December 29, 2026 · Manage disputes through pre-arbitration and arbitration|Manage disputes through pre-arbitration and arbitration]] — Stripe dispute arbitration guide for eligible businesses handling Visa and Mastercard deadlines, submitting appeals and simulating outcomes in testing.
- [[source-stripe-disputes-categories#December 29, 2026 · Dispute reason code categories|Dispute reason code categories]] — Stripe dispute reason code guide for selecting evidence by payment method, claim and product type, including qualifying Visa CE 3.0 disputes.
- [[source-stripe-disputes-how-disputes-work#December 29, 2026 · How disputes work|How disputes work]] — Stripe card dispute guide covering when to send evidence, how acceptance closes a case and when an enabled business may appeal an eligible decision.
- [[source-stripe-smart-disputes-setup#December 29, 2026 · Set up and configure Smart Disputes|Set up and configure Smart Disputes]] — Stripe Smart Disputes setup guide covering when to add evidence, send a manual response or enable auto-respond for an available response.
- [[source-stripe-smart-disputes#December 29, 2026 · Smart Disputes|Smart Disputes]] — Stripe Smart Disputes guide for eligible card disputes explains when Stripe sends a prepared response and when you need to submit evidence by the deadline.

- [[source-stripe-disputes-visa-compliance#December 29, 2026 · Visa compliance disputes|Visa compliance disputes]] — Stripe’s Visa compliance disputes API guide explains how to identify a case, close it irreversibly or acknowledge the network fee when submitting evidence.

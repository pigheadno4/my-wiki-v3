---
title: "Stripe Issuing — Handle Consumer Credit Issuing onboarding"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/onboarding"
raw_files:
  - "stripe-issuing-consumer-issuing-onboarding-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, onboarding, underwriting]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers exceptions in three Consumer Credit Issuing phases. The platform collects application data, underwriting and fraud checks follow during review, and the platform presents terms, records acceptance, and activates the policy. See [[source-stripe-issuing-consumer-issuing-integrate|the integration guide]] for the associated account and credit policy steps (onboarding raw lines 5–15).

## Application submission

- For an application rejection, the guide calls for an Adverse Action Notice (AAN) and an audit record. Stripe can send the notice and create the audit trail. If the rejection follows platform-managed origination fraud checks, notify Stripe. The example creates a connected account, creates an underwriting rejection record with at least the consumer’s name and email and omits underwriting information, then reports `application_rejected` with up to four reasons (raw lines 24–65).
- The guide calls for rejecting applications incomplete after 30 days from start. In Hosted Underwriting, Stripe handles the timer and rejection emails. The platform creates the consumer’s Issuing program on final Submit to trigger Stripe’s timer. In bring-your-own underwriting, the platform tracks time from entry into the application flow and reports `incomplete_application` for timeout (raw lines 67–72).
- Stripe still performs KYC when the platform has verified the consumer. When it requires a government ID, the Account `requirements` call for a document upload. The [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling|Connect verification guide]] covers the separate Account requirements workflow (raw lines 74–78).

## Application review

- The underwriting guide describes requests for additional information, such as a frozen credit file, and underwriting knock-out rules. Stripe sends the AAN or Notice of Incompleteness to the consumer and relays `issuing.credit_underwriting_record.updated` with `decision.type=application_rejected` to the platform. A consumer can reapply after unfreezing a file marked `frozen_file_at_credit_bureau`. The guide describes a soft credit pull for Hosted Underwriting at this review step. It labels reason codes as subject to change (raw lines 80–98).
- For a credit-report fraud alert with no phone number, Stripe requests identity documents by email and auto-rejects after 30 days without a response. If a phone number is present and the first call goes unanswered, Stripe sends an identity-verification notice and rejects after a second unanswered call. The guide also lists a document that cannot be verified or a consumer who confirms they never applied. Stripe sends the applicable notices. The platform can redirect a consumer to reapply after a missed verification window reported as `unable_to_verify_identity` (raw lines 100–115).

## Offer, activation, and watchlists

- The guide assigns the platform's approval display to its UI and the regulatory credit score disclosure to Stripe. Stripe performs the hard pull only after offer acceptance. If the file is frozen at that point, Stripe sends a notice and a webhook and the platform can redirect the consumer to reapply. The guide separately states a reset 30-day response window for the credit offer before an AAN. If the consumer adds a fraud alert between the soft and hard pulls, Stripe repeats fraud-alert verification (raw lines 117–132).
- A consumer who completed Accounts API onboarding still undergoes watchlist screening on later Cardholder creation. The guide uses `disabled` and `rejected` as screening descriptions, and says Stripe supplies needed personal data requirements for the disabled outcome. See [[stripe-issuing#Cardholders and cards]] for general Cardholder behavior and [[source-stripe-issuing-issuing-watchlist|the separate watchlist guide]] for that verification flow (raw lines 134–140).

The capture describes Stripe’s dated program guidance and links Reg B and verification documents separately. The dedicated [[source-stripe-issuing-credit-report-credit-decisions-and-manage-aans|decision reporting and notice guide]] covers the related workflow.

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-onboarding-2026-11-07|November 7, 2026 capture]]

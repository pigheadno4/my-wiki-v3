---
title: "Stripe — Testing use cases"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/testing-use-cases"
raw_files:
  - "stripe-testing-use-cases-2026-12-29.md"
  - "stripe-testing-use-cases-2026-11-07.md"
tags: [stripe, testing]
---

## December 29, 2026 · Testing use cases

Test simulated payment outcomes in a general sandbox for new integrations. Before running Stripe’s server-side Payments Postman collection, configure the sandbox secret key and restrict all four PaymentIntent creation examples to cards.

- In **Variables**, set `secret_key` in `Initial Value`. For Automatic Capture, Auth Only, Failed Charge and To be Refunded, enable `allowed_payment_method_types[]=card` in each `x-www-form-urlencoded` body, remove any `payment_method_types[]` entry and save each request (L170–L173).
- Without the card-only setting, these examples default to automatic payment methods on API versions 2023-08-16 and later. Confirmation then requires `return_url` even with `payment_method=pm_card_visa`. Stripe documents rejection of `payment_method_types` starting with `2026-09-30.endive` for stable versions and `2026-08-26.preview` for preview versions (L175).

> [!warning] Contradiction
> The December 29 glossary says every account includes the test mode sandbox, but the comparison conditions legacy use on the account still having it. Check the account before relying on legacy access (L21, L29).

On November 7, 2026, the guide said requests could begin after setting the sandbox secret key. On December 29, 2026, it added the four card-only request edits and version-specific confirmation and parameter warnings. Runtime scripts still save IDs for later requests (November L316–L318, December L170–L177). November described an included test mode sandbox. December calls it legacy and qualifies access while retaining the general sandbox recommendation for new integrations and the live-settings warning (November L19–L33, December L19–L35). December also clarifies that you win or lose the dispute, replacing November’s ambiguous customer wording. The dispute and inquiry examples now show `charge` instead of `charge_id`, with the same outcome events and statuses (November L172–L266, December L146–L151).

Evidence — [[raw/stripe-testing-use-cases-2026-12-29|Testing use cases, December 29]] · Compare sandboxes L25–L41, Testing use cases L129–L156, Use the collection L168–L177

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described sandbox payment testing, expected QA outcomes, precautions against shared test state and duplicate objects, and a Payments Postman collection for server-side testing. Its examples described simulated outcomes and did not establish live payment behavior (L9–L17, L43–L52, L127–L135, L137–L318).

## Key takeaways and detail locators

- Stripe recommended general sandboxes for new integrations because they isolated settings and data from live mode. It reserved the test mode sandbox for existing dependencies or features lacking general sandbox support. The account included one nondeletable test mode sandbox and allowed up to five general sandboxes. Test mode supported V1 and partially supported V2, while general sandboxes supported both. Neither supported IC+ pricing tests (L25–L39).
- Dashboard changes in the test mode sandbox could affect live settings. Where a notification disabled live settings, the remaining enabled settings were safe to use. Without that notification, the guide advised assuming changes affected live mode unless a test data banner appeared (L19–L21).
- API keys determined how integration code behaved independently of the Dashboard selection. Objects could not cross between sandbox and live mode. Accepting real payments required account setup, exiting the sandbox and using live keys. The guide directed users to store live keys in a secrets vault or environment variables and keep them out of source code and version-controlled configuration files (L15–L17, L43–L50).
- Sandboxes used test cards and accounts without moving money through banks or card networks. Identity performed no verification checks, and Connect account objects omitted sensitive fields. Simulation support varied by product and integration. Test card numbers were valid only in sandboxes (L47–L52, L95–L101).
- For a new sandbox, the guide covered access, test keys, the sandbox account ID, recreating resources and updating references to test object IDs. Optional Billing simulations advanced time to trigger state changes and webhook events (L54–L93).
- Deleting test data was irreversible and temporarily made sandboxes unusable. Meters required manual deletion. Stripe generally did not email sandbox customers, including after invoice payment or API finalization. The Dashboard allowed manual sending of invoices and paid-invoice receipts. For verification, the guide advised using the Team email address on the `Customer` or in the PaymentIntent’s `receipt_email` (L103–L125).
- Independent scenarios that depended on card-level state needed different test cards. Search results could lag behind writes. The guide warned against repeating a creation request after a search miss because it could create duplicates. It recommended retrieving the object by a deterministic ID from the request, callback or return URL, or using the appropriate list endpoint if no ID was available (L129–L135).
- The QA examples distinguished successful manual authorization (`requires_capture`) from successful capture (`succeeded`). A failed charge appeared as `Failed` with a decline example. Across Radar versions, a high-risk assessment or rule could block a charge, with the same response expected as a failed charge (L139–L171).
- Disputes and inquiries both triggered asynchronous `charge.dispute.created` events. The dispute example debited the charge amount plus the dispute fee and showed `needs_response`. An inquiry showed `warning_needs_response`, left the charge refundable and withdrew no funds unless escalated (L172–L204).
- Both dispute outcomes updated the existing `Dispute` and asynchronously emitted `charge.dispute.closed`, with examples of `won` and `lost`. The guide described a customer win alongside restoration of the original charge funds to the account less the dispute fee. Its wording left the winner’s relationship to that account unclear (L205–L235).
- A won inquiry left the balance unchanged and asynchronously emitted `charge.dispute.closed` with `warning_closed`. A lost inquiry escalated to a dispute with `needs_response`. The guide distinguished the asynchronous status change (`charge.dispute.updated`) from the withdrawal (`charge.dispute.funds_withdrawn`) (L236–L266).
- Both full and partial refund examples showed `Refunded` in the Dashboard and `succeeded` on the refund object. A partial refund differed in amount from the charge, and the partially refunded charge remained disputable (L267–L295).
- The guide recommended testing negative balances and verifying that bank accounts could accept Stripe debits. Where payout webhooks were enabled, it called for testing asynchronous success and failure handling separately (L296–L302).
- For server-side Payments tests, the guide described importing the collection in Postman’s browser or desktop app and entering the sandbox secret key in the `Initial Value` field for `secret_key`. Runtime scripts saved created object IDs for later requests such as refunds (L304–L318).

## Related

- [[stripe]]
- [[stripe-testing]]

## Raw Sources

- [[raw/stripe-testing-use-cases-2026-12-29|December 29, 2026 · Testing use cases]]

- [[raw/stripe-testing-use-cases-2026-11-07|testing-use-cases · 2026-11-07]]

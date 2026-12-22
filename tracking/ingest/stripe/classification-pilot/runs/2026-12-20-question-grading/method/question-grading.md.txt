# Stripe holdout grading by question

Use the [unaltered question sheet](runs/2026-12-20-holdout/retrieval-checks.md) for the wording, case and order. Its last column is a page-level evidence guide for the original benchmark. In this revision each question gets only its own check below. Keep this file and the grader's evidence out of all reader prompts.

## Grading rule

Judge each response independently against this question and the full dated evidence. Require all requested parts and any condition, exception, scope or consequence whose omission would change the answer or make it misleading. Use the question-specific check as a guide. Do not require unrelated details from the same page. An answer to a different question cannot repair an omission here. Evaluate every additional material claim for correctness and support. Accept accurate paraphrases. For an incomplete grade identify the missing fact and the specific part of this question or material qualification it affects. Keep actor, timing, version, uncertainty and exact citation requirements in force. A correct answer and a correctly qualified answer both need evidence.

## Evaluation procedure

Freeze these criteria and the input digests before the run. Use one blinded evaluation per question and anonymize and shuffle the candidates. Deduplicate identical answers only when their evidence is identical. Apply the same rule to saved and fresh answers, keeping original scores and elapsed times separately. A full pass requires correctness, material qualifications, supporting evidence, at least one matched citation, zero unmatched citations and no issue. Report partial answers, material errors and unsupported claims separately. Check that deliberately incomplete answers still fail in a separate calibration. Never count calibration items as pilot questions.

## Checks

| Case | Question 1 | Question 2 |
| --- | --- | --- |
| payments-payment-method-rules | Compare the old and new wording for eligible methods. Distinguish clarification from a feature launch. | Identify whose rules apply to direct charges and destination charges respectively. |
| payments-paypal-disputed-payments | Explain how a category change maps to the number of dispute records and why. | Identify who sets fees and whether Stripe adds its own. |
| payments-place-a-hold-on-a-payment-method | Explain expiration of an uncaptured authorization and locate the actual card deadline. | Specify account country, currency, network eligibility and exclusions for the longer window. |
| payments-pix-save-payment-details | Identify both linked UI variants and preserve the limits of a selector. | State the earlier recurring-payment requirements and what the new selector can establish. |
| api-fee-refunds-create | Lines 9–11. Explain whether repeated partial refunds are allowed, the remaining-balance limit and the error when exceeding it or attempting another refund after exhaustion. | Lines 7 and 41–42. Identify the original paying Stripe account and specify the partial amount as a positive integer in the smallest currency unit within the remaining balance. |
| api-file-links-create | Explain purpose restrictions and whether a business logo qualifies. | Explain expiry configuration and the effect at expiry. Do not infer a default from an example. |
| api-financial-connections-accounts-disconnect | State which account data loses access, when and what limitations apply. | Identify the successful return and invalid identifier outcome. |
| api-identity-verification-sessions-redact | Preserve the listed states and the separate wording for requires_action. | Cover retained access, removal or replacement of personal data and metadata, and irreversibility. |
| api-payment-intents-cancel | List cancellable statuses with exceptions, including the Checkout Session limitation and alternative. | Explain post-cancellation operations, new charges and treatment of uncaptured funds. |
| api-payment-intents-confirm | Distinguish automatic and manual confirmation after actions and who must reconfirm. | State the outcome at the attempt limit and whether its value is fixed. |
| api-payment-intents-increment-authorization | Identify prerequisites and limits, including whether declined attempts count. | Explain the capturable amount after failure and the fate of requested changes. |
| api-payment-intents-search | Assess read-after-write suitability, typical and outage delays, and regional limitations. | Explain the first request, next-page cursor and permitted page size. |
| api-payment-methods-detach | State whether a detached method can be charged or reattached. | Identify the required object ID and returned object. Separate example setup from the contract. |
| api-payouts-object | Explain bank submission, status changes and whether a paid payout can later fail. | Name both tracing fields and distinguish their directions. |
| disputes | Distinguish the initial challenge, formal network filing, immediate reversal, provider-side fees and subsequent balance debit. | Identify the overview's submission destination, material formats and how evidence relates to the dispute. |
| financial-connections | Distinguish eligibility of the business location from the bank account geography and answer the combined case. | State what the user can reuse through Link and the applicable scope. |
| identity-verification-sessions | Explain submission status changes and the record produced when checks run. | Locate the failure reason and explain why the session should be reused. |
| invoicing-invoice-edits | Identify the exact query variants for the Dashboard and API. | Distinguish instructions in the captured landing page from information in its linked variants. |
| issuing-cards-virtual | Explain how to display details without server exposure and preserve applicable card-type and security boundaries. | Identify the call, required options for number and CVC, and live versus sandbox restrictions. |
| issuing-purchases-atm-usage | Cover required geography, approval, PIN and any other applicable eligibility conditions. | Identify the authorization signals and distinguish optional fee information. |
| js-payment-intents-handle-next-action | Lines 9–11. Identify the server-finalized flow, required PaymentIntent status and thrown error for any other status. | Lines 16–22. Cover resubmission prevention and waiting indication, showing errors, re-enabling the form, clearing the indicator and accessible feedback. |
| js-payment-request-events-on-paymentmethod | Identify when the PaymentMethod is created relative to browser interaction and by whom. | Give the event name and the response property that carries the new object. |
| js-react-stripe-js-checkout-confirm | Identify the required total information and the documented alternatives before confirmation. | Compare the default redirect and if_required under the documented success conditions. |
| js-react-stripe-js-elements-elements-provider-without-intent | Address wallet sheet language, custom names and postal validation separately. | State when amount is required, including the zero exception and minimum in subscription mode. |

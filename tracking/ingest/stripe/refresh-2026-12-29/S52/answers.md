# S52 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S4275 · Fraud prevention rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-rules.md` → `raw/stripe-radar-rules-2026-12-29.md`.

**For Fraud prevention rules, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Radar to choose how Stripe handles matching future payments or how a platform responds when a connected account is reassessed. Dashboard custom rules require plan support and creation is limited to the account owner, administrators and developers, with up to 200 transaction rules and 100 account rules (2026-12-29 lines 15–23, 183–209). Request 3DS runs first only for Checkout, Payment Intents and Setup Intents, and the issuer might not perform it. Contact Stripe for Allow access because Allow overrides matching rules and risk assessment. Review preserves normal processing and only successful payments enter the queue (lines 78–88, 204–208, 275–277, 306–315, 335). Test before enabling. Supported built-in and custom transaction rules default to 100% enforcement, with 0% for shadow evaluation. Enabling a rule or changing rollout affects live evaluations (lines 215–246, 343–345). For platforms, Stripe recommends testing review before pausing payouts, which also raises a review. Activation covers existing and future accounts (lines 196, 447–461).

PASS · Q1 concerns configuring, testing and enforcing Stripe Radar fraud prevention rules. The answer correctly identifies eligible creators, plan support, rule limits, payment and connected account triggers, 3DS restrictions, Allow access and precedence, successful-payment review eligibility, allocation defaults and platform payout-pause consequences. The 2026-12-29 capture supports these points at lines 15–23, 78–88, 183–246, 275–277, 306–315, 335, 343–345 and 447–461.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide limited allocation to custom transaction rules and used a rule type with a prefilled action (lines 211–244, 440–454). The 2026-12-29 guide includes supported built-in rules and directs readers to select **Payment is attempted** or **Connected account is reassessed**, choose an action and enter the condition separately (lines 215–246, 447–461). It adds MCP agent controls and warns that enabling rules or changing rollout affects live evaluations (lines 11–13, 343–345). Both captures retain 100% default allocation, 0% shadow evaluation, consistent retry buckets, future-only payment rules and activation for existing and future accounts (2026-11-07 lines 200–205, 228–244, 451–454 and 2026-12-29 lines 204–209, 232–246, 458–461). December clarifies that the 5% example is approximate and retry consistency concerns rollout inclusion (2026-11-07 lines 230–232 and 2026-12-29 lines 234–236). December also removes the amount qualification from the descriptions of the Request 3DS and Block examples in the edge-case section. Neither capture included an amount condition in those predicates (2026-11-07 lines 175–176 and 2026-12-29 lines 179–180). The Block risk-score description now refers to blocked payments where November referred to allowed payments (2026-11-07 line 390 and 2026-12-29 line 397). These wording corrections do not establish a change in payment processing.

PASS · Q2 concerns changes to the same Radar rules guide. The November editor and custom-transaction-only allocation scope are documented at 2026-11-07 lines 211–244 and 440–454. December adds separate triggers, actions and conditions, supported built-in rule allocation and MCP management with a live-evaluation warning at 2026-12-29 lines 11–13, 215–246, 343–345 and 447–461. Both captures retain default and shadow allocation, retry grouping, future-only payment scope and activation for existing and future accounts. The approximate rollout example and retry wording are accurately distinguished at November lines 230–232 and December lines 234–236. The edge-case descriptions and Block risk-score corrections match November lines 175–176 and 390 and December lines 179–180 and 397.

## S4298 · Payout reconciliation report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-payout-reconciliation.md` → `raw/stripe-reports-payout-reconciliation-2026-12-29.md`.

**For Payout reconciliation report, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Payout reconciliation report to match an automatic payout to its settlement batch. The December 29, 2026 guide covers accounts with automatic payouts and manual-payout platforms whose connected accounts have automatic payouts enabled. Other manual-payout users and those reconciling their balance like a bank account should use the Balance report. Users reconcile instant payouts themselves (L11–15). Select the period when the payout affects the Stripe balance, widen it if uncertain, download the itemized CSV and match rows by `automatic_payout_id` (L19–26, L57). The API requires `interval_start <= payout_balance_transaction.available_on < interval_end` plus other eligibility conditions. Each itemized transaction has its own `available_on`. The payout timestamp does not establish bank receipt. Supported versions use `timezone` only to format the effective time, defaulting to UTC. Legacy versions without time zone support use UTC (L49–55, L103–107). Dashboard reports cover complete days, the API supports partial days and data can lag a deposit (L59–63). Itemized PDFs are limited to 5,000 rows where offered. CSV is available to all accounts (L39).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe instructed readers to select the estimated bank arrival date and described `automatic_payout_effective_at` as both expected arrival and balance deduction (L20, L49, L95–96). On December 29, 2026, Stripe instructed readers to use the payout balance transaction’s `available_on`, distinguish it from each itemized row’s `available_on` and match by `automatic_payout_id`. Expected arrival and bank receipt cannot be inferred from that timestamp. The API interval includes its start and excludes its end, subject to other eligibility conditions. `timezone` formats the output without reinterpreting interval timestamps (L20, L49–57, L103–107). The same `payout_reconciliation.itemized.7` table newly lists optional Terminal location and reader IDs for payments created with a Terminal reader (November 7 L89–91, L167–171, December 29 L97–99, L175–181). Both captures retain the automatic-payout eligibility rule, manual-platform exception, responsibility for instant payout reconciliation and itemized CSV workflow (both L13–15, L21–22). The captures establish revised guidance without dating any implementation change.

Approved in the independent source review.

## S3111 · Send payouts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-send-money.md` → `raw/stripe-global-payouts-send-money-2026-12-29.md`.

**For Send payouts, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to pay a recipient from a Stripe Treasury financial account. In the Dashboard, select the recipient, amount and method, review the finalized exchange rate if converting currencies, then send. US businesses should mark ACH wages or salaries to US bank accounts as payroll (lines 9–34). For API payouts, check `balance.available` and active recipient capabilities. Sandbox secret keys work. Live requests require a limited-permission secret key with Financial Accounts read and Recipient Configuration, Payout Methods, Outbound Payments and Payout Intents write permissions (lines 71–99). The guide recommends `PayoutIntent` for US and UK senders and requires it for UK cross-border payouts. Supply the financial account, source currency, recipient and amount in minor units with currency. Review `next_action.confirm.fields_to_review` when confirmation is required and refresh an expired FX lock before reconfirming (lines 63–69, 105–108, 124–137, 167–191). To request domestic US RTP, set `to.payout_method_options.bank_account.preferred_networks` to `["rtp"]`. The recipient needs active `bank_accounts.rtp` and bank support that cannot be checked in advance (lines 256–288, 561–593). For GBP payouts from a UK financial account to a UK bank account, CoP results can be reused for future payouts from the same sender to the same recipient and bank account until the recipient’s legal name or business type changes. Only proceed without a match if confident of account ownership because funds might be unrecoverable (lines 36–48, 199–252, 412–414, 449–464). Private-preview Dashboard SEPA payouts within the Eurozone must be sent within five minutes of VoP. Private-preview API VoP requires a fresh check for each `OutboundPayment` or `OutboundTransfer` from an EU financial account to an EU bank account. For `OutboundPayment`, pass its ID before the five-minute expiry (lines 50–59, 468–510). Schedule only Intents that need no confirmation, from tomorrow through 180 days ahead. Stripe reserves no funds and starts sending at 09:00 in the sender country’s local time zone. Arrival can be later. A failed scheduled payout needs a new Intent. Other failed attempts require intervention, and direct failed or returned payouts need a new `OutboundPayment` after correction. `posted` establishes that funds left the source account, without proving receipt (lines 331–358, 380–394, 611–630, 638–686).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide said more than 160 recipient markets and documented UK CoP, with no RTP or SEPA Instant entries in either network table (lines 7, 32–44, 94–105, 352–423). December 29, 2026 says more than 100 markets and adds domestic US `rtp`, domestic Eurozone and cross-border `sepa_instant`, and private-preview VoP. The figures do not establish an actual reduction in coverage. To request domestic US RTP, set `preferred_networks` to `["rtp"]`. The recipient needs active `bank_accounts.rtp` and a supporting bank (December lines 7, 111–122, 256–288, 512–523, 561–593). Private-preview Dashboard Eurozone SEPA payouts have a five-minute VoP deadline. Private-preview API payouts from an EU financial account to an EU bank account by `OutboundPayment` or `OutboundTransfer` consume a fresh check per payout, with a five-minute expiry (December lines 50–59, 468–510). Both guides allow UK domestic GBP CoP reuse for future payouts from the same sender to the same recipient and bank account until the recipient’s legal name or business type changes (November lines 184, 233–235, 358, 408, December lines 201, 250–252, 414, 464). December adds **Mark as payroll expense** for US businesses paying wages or salaries by ACH to US bank accounts, while both API paths retain `transaction_purpose` set to `payroll` (November lines 15–32, 237–241, 473–475, December lines 32–34, 290–296, 607–609). December adds limited-permission key template instructions and keeps the same five permissions, sandbox support and live full-access exclusion (November lines 56–64, December lines 71–81). The Dashboard scheduling section drops November’s Support instruction without establishing access for every account. Both captures keep the 180-day maximum, no advance funds hold, API confirmation exclusions and new-Intent requirement after scheduled failure (November lines 301, 504–552, December lines 356, 638–686). Both require `PayoutIntent` for UK cross-border payouts and treat each `OutboundPayment` as one attempt (November lines 48–54, December lines 63–69). Standard direct create/retrieve and both descriptor examples change from `2026-10-28.preview` to `2026-12-16.preview`, while core Intent creation still illustrates `2026-10-28.endive` (November lines 122–125, 440–469, 568–618, December lines 139–142, 540–559, 595–603, 702–752). The captures document example changes without establishing an API migration or rollout.

Approved in the independent source review.

## S3110 · Recipient requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-recipient-requirements.md` → `raw/stripe-global-payouts-recipient-requirements-2026-12-29.md`.

**For Recipient requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

To onboard a Stripe Global Payouts recipient, select the sender’s US or UK table, then match the recipient’s business type, country, receiving currency and payout method. Collect the information in that row. For API creation or updates, use the recipient’s two-letter ISO 3166-1 alpha-2 code in `identity.country`. Request access for currencies marked private preview (Recipient requirements, December 29, 2026, lines 7–21, 177–179, 335–339 and 488–490). A US sender paying an individual in Bangladesh by BDT local bank method needs email, name, date of birth, NID or e-TIN and address. A BDT wire requires email, name, ID and phone number (lines 193–194). The matrix omits private-preview markers for Bangladesh BDT and Brazil BRL Pix (lines 34–36, 44, 192–194, 202, 352–353 and 503–504). Supported recipient countries places both currencies in private preview, requires an access request for API payouts and restricts Pix to US senders (December 29, 2026, lines 17–21, 31, 44 and 51). The separate USDC and OUSD public preview covers US businesses outside New York paying recipients with wallets in supported countries and regions. New York businesses are directed to request early access. Collect email, individual or company name and address, and never submit `Global` as the country code (Recipient requirements, December 29, 2026, lines 639–648).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Recipient requirements tables listed only private-preview USD wires for Bangladesh, omitted Brazil Pix and required an address for Bahamas BSD wires without explicitly excluding PO boxes (lines 30–38, 168–176, 308–316 and 444–452). The December 29, 2026 tables add BDT wires for US and UK senders, BDT local bank payouts and Brazil BRL Pix for US senders, and a PO box exclusion for Bahamas BSD wires for both sender countries and recipient types (lines 32–45, 190–203, 350–360 and 501–511). The new BDT and BRL rows lack private-preview markers, but Supported recipient countries places both currencies in private preview, directs senders to request API access and limits Pix to US senders (December 29, 2026, lines 17–21, 31, 44 and 51). The added rows do not establish unrestricted availability. Both Recipient requirements captures retain the recipient’s two-letter ISO country code for API creation and updates and the access request for private-preview currencies (lines 13–15 in each). The USDC and OUSD public-preview sender restrictions, wallet requirement and recipient information also remain unchanged (November 7, 2026, lines 569–578 and December 29, 2026, lines 639–648).

Approved in the independent source review.

## S3672 · ACH Direct Debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-ach-direct-debit.md` → `raw/stripe-payments-ach-direct-debit-2026-12-29.md`.

**For ACH Direct Debit payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept ACH Direct Debit from US customers, obtain a mandate, verify the US bank account and provide the account holder’s name in `billing_details`. Include their complete address when the merchant of record is outside the US. The December 29, 2026 guide lists USD presentment, a 0.50 USD minimum, US and specified European business locations, Canada in private preview and industry restrictions. Activation is subject to review. Confirmation can take up to four business days and payment can still fail (lines 9–20, 60–97, 208–210, 304–320). Keep manual entry enabled for accounts without instant verification. If the customer does not complete microdeposit verification within 10 days, the `PaymentIntent` or `SetupIntent` reverts to requiring new payment method details (lines 322–332). For Connect, activate `us_bank_account_ach_payments` on the platform and each participating connected account (lines 365–367).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe’s November 7, 2026 guide marked partial refunds and in-app payments unsupported. Its December 29, 2026 guide marks both supported. Both allow 180 days from the original payment to submit a refund and describe uncancelable asynchronous refunds taking up to three business days (November lines 125–138, 340–347, December lines 124–137, 334–342). December explicitly advises keeping manual entry enabled when instant verification is unavailable. Both guides state that if the customer does not complete microdeposit verification within 10 days, the `PaymentIntent` or `SetupIntent` reverts to requiring new payment method details (November lines 336–338, December lines 328–332). December describes settlement in a supported currency where November specified local currency, with USD presentment unchanged (November lines 84–98, December lines 83–97). These are documentation changes with no stated rollout date.

Approved in the independent source review.

## S4842 · Send money to recipients and financial accounts you don't own

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-treasury-connect-moving-money-out-of-outbound-payments.md` → `raw/stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-12-29.md`.

**For Send money to recipients and financial accounts you don't own, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide shows how a platform or connected account sends funds to a third party or another owner’s financial account. Use `OutboundTransfers` for same-owner movements. For a third party, onboard the recipient, verify active network capabilities and obtain the account and payout method IDs plus the sending financial account ID. GBP payments to UK bank accounts require Confirmation of Payee (L5–40, L451–459). Choose separately gated private-preview `PayoutIntent` for review or scheduling. Omit `confirmation_method` and schedule from tomorrow through 180 days ahead only if confirmation is unnecessary. Stripe reserves no funds and sends at 09:00 sender local time. A failed scheduled payout requires a new intent. Use `OutboundPayment` for separately owned financial accounts or an immediate single attempt. Retry a failed or returned payment with a new object (L22–28, L46, L138–146, L316–329, L389–449). US private-preview Check Send requires separate access and active paper-check capabilities on both the sending financial account owner and recipient. For a mailed `OutboundPayment` check, stop payment before deposit only when `processing` and `cancelable` is `true`. Confirm `canceled` before replacement because Stripe does not reissue it automatically (L148–157, L809–818, L953–957).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 US private-preview table listed wire, push-to-card and RTP capabilities as `bank_accounts.wire`, `card` and `bank_accounts.instant`, although card setup requested `cards` (L254–264, L399–413). The December 29, 2026 table uses `bank_accounts.fedwire`, `cards` and `bank_accounts.rtp`, resolving the card discrepancy, and adds `paper_checks` with estimated arrival in 1–5 business days. The guide adds separately gated US Check Send instructions for both APIs and stop-payment rules for `OutboundPayment` checks (L148–243, L376–387, L522–538, L809–957). Examples changed from `2026-10-28.preview` to `2026-12-16.preview` (November L74–77, December L69–72). Both captures retain staged private-preview `PayoutIntent` versus immediate single-attempt `OutboundPayment`, the wire request value `wire`, and the RTP eligibility and speed value `instant`. Wire, push-to-card and RTP remain documented as irreversible (November L20–33, L386–393, L443–458, L486, December L20–28, L509–516, L566–581, L609).

Approved in the independent source review.

## S4277 · Rules reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-rules-reference.md` → `raw/stripe-radar-rules-reference-2026-12-29.md`.

**For Rules reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

Write `{action} if {condition}` using supported attributes and choose the action for the affected payment or account. On December 29, 2026, Stripe documents Request 3DS where supported with Payment Intents or Checkout, followed regardless of match by Allow, Block, private-preview Reroute and Review. Allow skips later rules but cannot guarantee issuer approval. Block rejects the payment. Radar rejects Block rules using `bank_initiated_return_score` at save time. A high score indicates return risk and does not establish fraud. Reroute prevents bank submission and funds movement, ends the charge without retry and requires the customer to use another payment method. Payment Review permits charging the customer (lines 13–25, 48–87). A supporting Radar plan lets platforms review connected accounts with or without pausing payouts (lines 44–46, 89–102). Separate private-preview Treasury rules cover connected-account inbound transfers and received credits. Review allows processing unless an eligible hold in days applies. The longest matching hold sets the deadline, subject to Stripe extending the hold or blocking the transaction. Accept to release or block to reject before expiry. Inaction releases the hold, after which acceptance only dismisses the review. Holds cannot speed availability. UK and EU businesses and RTP received credits receive review without a hold (lines 104–124).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed Request 3DS, Allow, Block and Review and described private-preview Treasury Review as permitting processing (lines 13–24, 55–75, 92–102). On December 29, 2026, it inserts private-preview Reroute after Block and before Review. The rerouted charge is final, moves no funds and requires a different payment method. `bank_initiated_return_score` cannot be used in Block rules (lines 13–25, 65–85). December also documents optional holds in days for connected-account Treasury inbound transfers and received credits. The longest matching hold applies, with acceptance or blocking before expiry and automatic release on inaction. Stripe can extend or block. UK and EU businesses and RTP received credits get review without a hold (lines 104–124). Both captures retain continued evaluation after Request 3DS and plan-dependent connected-account review with optional payout pauses (November lines 38–40, 61, 77–90 and December lines 44–46, 67, 89–102). December aligns the account metadata example with the double-colon template, pairs country and state to avoid ambiguous subdivision codes and explains that fixed-value attributes such as `risk_level` reject ordering comparisons. November showed a single closing colon in the example, California by state alone and an equality-only gloss for strings. The general operator matrix stayed the same. These edits clarify the documented examples without establishing a runtime change (November lines 197–223, 285–299, 390–397 and December lines 219–245, 307–321, 412–419).

Approved in the independent source review.

## S2751 · Collection, validation and verification of tax reporting information (non-US)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-platform-tax-reporting-collection.md` → `raw/stripe-connect-platform-tax-reporting-collection-2026-12-29.md`.

**For Collection, validation and verification of tax reporting information (non-US), what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide describes a non-US private preview requiring an early-access request. A platform can add tax requirements to a connected account through Accounts v1 create or update using `additional_verifications[tax_reporting][requested]=true` and remove them with `requested=false`. Existing onboarding prompts for the information. `account.updated` signals a requirements change. Unsatisfied requirements appear as `currently_due` or `past_due`, with `pending_verification` where applicable (lines 9–108). Choose fields by country and business structure. Individuals, sole proprietorships and single-member LLCs use the representative’s personal tax details. Canadian BN9 verification can succeed through a fallback registry without confirming GST/HST registration. BN15 uses only GST/HST records (lines 110–133, 185–188). All four actions require the relevant fields. `collect` skips checks, `validate` requires correct formats, `verify` also requires successful verification where applicable and `attempt_verify` tolerates verification-only failure (lines 190–246). If requirements remain unmet, the first independent limit reached can disable payouts alone or payouts and charges until satisfaction. Enforcement can be immediate, time-based or based on processing volume. Thirty days and USD 300 are examples (lines 248–321).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Stripe guide listed Canadian entity BN9 and BN15 collection but verification only for BN15 (lines 146–149). December 29, 2026 documents both. Stripe checks GST/HST records first for BN9 and tries another business registry on failure, so successful BN9 verification alone does not confirm GST/HST registration. BN15 uses GST/HST records exclusively (lines 133, 185–188). For Cyprus and Romania entities, November assigned TIC and CIF to `company.registration_number` and HE and J to `company.tax_id`. December reverses those assignments. Germany’s entity `company.registration_number` changes from Steuer-Identifikationsnummer to Steuernummer and the table adds Handelsregisternummer in `company.tax_id`. Italy’s entity Codice Fiscale field changes from `company.fiscale_code` to `company.fiscal_code` (November 7, lines 161–165, 201–203, 231–235, 285–289. December 29, lines 137, 149, 157, 173). Spain’s individual and entity NIF description changes from 8–9 digits or a letter at each end of seven digits to exactly seven digits between two characters that may each be a letter or digit. VAT uses `ES` plus that format. The UK entity CRN’s 5–8 digit option becomes 7–8 digits including leading zeros. The 10-digit and letter-prefixed alternatives remain (November 7, lines 306–311, 319. December 29, lines 178–179, 183). Both captures retain the non-US private-preview Accounts v1 setup, four action outcomes and first-trigger enforcement rules (November 7, lines 9–120, 321–452. December 29, lines 9–120, 190–321). These are documented differences, with no rollout date established.

Approved in the independent source review.

## S4852 · Convert funds between currencies

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-convert-funds.md` → `raw/stripe-treasury-convert-funds-2026-12-29.md`.

**For Convert funds between currencies, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide describes converting settled funds within a payments balance or one financial account in AU, CA, CH, EU, GB, LI, NO, SG and US. Choose a supported pair under **Balances > Convert**, enter the amount and click **Submit**. Stripe applies the mid-market rate and a conversion fee. Destination funds become available immediately after completion. Use **Transfer funds** for movement between financial accounts (L9–L40). Some available payments balance funds may be ineligible, and daily automatic payouts affect the amount available. Switching to manual payouts can keep funds available for conversion. To retain daily automatic payouts, consider setting a minimum balance (L50–L52). The guide links to currency and pricing details without stating numerical limits (L11, L29–L32). For supported stablecoin and fiat balances held in a financial account, USD conversions with OUSD or USDC involve no foreign exchange. Other pairs in this flow use the current exchange rate (L54–L58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed users to **Treasury > Convert**, supplied country pricing tables, daily limits and source-currency minimums, and labeled the API and embedded currency management as private previews (L9, L27–L39, L41–L817, L823–L839). On December 29, 2026, Stripe directed users to **Balances > Convert**, explained the mid-market rate and fee, routed transfers between financial accounts separately and warned that some available payments balance funds may be ineligible (L9–L13, L29–L40, L50–L52). Separate links cover pricing, API use, connected accounts and agents. The revised guide alone establishes no change in numerical limits, pricing or preview status (L11, L32, L42–L48). Both captures list the same regions, require settled funds, describe immediate availability upon conversion and preserve the USD exception for OUSD and USDC (November 7 L9–L25, L819–L821, L843–L845 and December 29 L9, L15–L32, L50–L58).

Approved in the independent source review.

## S4841 · Fund a financial account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-treasury-connect-moving-money-fund-a-financial-account.md` → `raw/stripe-treasury-connect-moving-money-fund-a-financial-account-2026-12-29.md`.

**For Fund a financial account, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose how to add funds based on ownership, authorization and when the money must be usable. The December 29, 2026 Stripe guide lists instant availability for a platform moving its own payments balance to its financial accounts or a connected account’s balance to that account’s financial accounts. Existing financial account transfers are also instant. Use `OutboundTransfer` for the same owner and `OutboundPayment` between different connected accounts or between a platform and a connected account (L11–19, L25–60, L424–429). For a bank push, Stripe advises using your own bank account and retrieving country-specific `FinancialAddress` credentials once active. Allow one business day, initially seven days for the first 5,000 GBP (L14, L65–71, L159–171). A platform or connected account can initiate a linked-bank debit into that connected account’s financial account in the US or GB private preview. Allow 3–5 business days. The connected account needs `money_manager`, the active regional `business_storage.inbound.usd` or `business_storage.inbound.gbp` capability and an eligible credential. US access is commercial only. UK Bacs requires recorded consent and an active mandate. While Bacs authorization is pending, the platform must prevent new inbound transfers using that GB bank account credential. Authorization can take up to three business days. Watch for `available` to establish usability and handle possible later returns (L15, L184–219, L223–241, L298–309, L324–325, L349–359, L381–392). US remote check capture takes 2–6 business days and requires separate private-preview access plus `money_manager` and `merchant` with active `us_paper_check_payments` (L16, L394–402). Automatic transfers are instant when triggered and require automatic payouts for activation. Only one destination is allowed per currency. A capped rule requires a bank account for the currency to receive the excess, while `transfer_all` requires no external bank account (L19, L516–560).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe illustrated UK Bacs mandate creation with `2026-10-28.preview` (L237–257). On December 29, 2026, the example uses `2026-12-16.preview` (L239–259). The revised credential placeholder still refers to the connected account’s GB bank account credential. Both captures require online acceptance evidence, limit an optional valid Bacs reference prefix to 10 characters and require an active mandate before a Bacs debit. Both use `2026-06-24.preview` for the USD and GBP inbound transfer examples (November 7 L237–265, L313–377, December 29 L239–267, L315–379). December adds a regional timing reference, while the funding table and separate US check acceptance access requirement remain equivalent (November 7 L11–23, L392–400, December 29 L11–25, L394–402). The captures document an example version change without establishing a required migration or a change in eligibility.

Approved in the independent source review.

## S4765 · Test Stripe Terminal

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-testing.md` → `raw/stripe-terminal-references-testing-2026-12-29.md`.

**For Test Stripe Terminal, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide recommends testing Stripe Terminal with the simulator before ordering a reader, then checking the full hardware integration with a physical test card. Mobile wallets cannot be tested in a sandbox (L9–L14). Create or select a general sandbox and keep its secret key only on the back end in an environment variable or secrets manager, outside the point-of-sale app. SDK integrations with a back-end token provider use that key to create connection tokens. Keep `PaymentIntent` objects and any persisted readers or locations in the same sandbox and account context. An SDK-simulated reader needs no persisted reader record (L16–L18). SDKs simulate presentment automatically as needed. Server-driven integrations call `present_payment_method` (L34, L95). Use `testReaderUpdate` only in a sandbox. The standard physical test card requires a Stripe pre-certified reader and sandbox API access. Live mode returns an error (L144, L293). Verify the payment in **Payments** in the same Dashboard sandbox because `livemode=false` cannot identify it (L20).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide moved from testing stages directly to simulator instructions (L9–L16). On December 29, 2026, it added instructions to create or select a general sandbox, keep its secret key exclusively on the back end, use it for connection tokens when the SDK uses a back-end token provider, and create `PaymentIntent` objects and persisted reader or location resources in the same sandbox and account context. It clarified that SDK-simulated readers need no persisted reader record and that verification requires checking **Payments** in the same Dashboard sandbox because `livemode=false` only establishes non-live status (L16–L20). Both captures recommend simulator testing before hardware testing, exclude sandbox mobile wallets, distinguish automatic SDK presentment from server-driven `present_payment_method`, and restrict `testReaderUpdate` and standard physical test cards to sandbox use (November 7 L9–L14, L28, L89, L138, L287, December 29 L9–L14, L34, L95, L144, L293). The changed reader ID placeholder in the examples documents no change to the operation (November 7 L92, L98, L124, December 29 L98, L104, L130).

Approved in the independent source review.

## S4550 · Routing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-routing.md` → `raw/stripe-stripe-apps-routing-2026-12-29.md`.

**For Routing, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide shows developers how to map named routes to bookmarkable Dashboard views with `createRoutes()`, `NavigationProvider` and `AppRouter`. Install the latest Stripe Apps CLI plugin. Adding `stripe.dashboard.fullpage` to an existing app requires SDK `9.2.1` or later and `stripe apps add view` (L7–22). In preview, start paths with `/`, avoid empty segments and duplicate parameter names, use lowercase letters, numbers, hyphens or underscores for static segments, and use letters, numbers or underscores for parameter names without a leading number. Wildcards must occupy the entire last segment (L93–113). Render required root layouts inside each route’s render function (L181–204). Only full-page views synchronize with the Dashboard URL and support the router, active-route hook, app navigation, redirects and search hooks. Other views can use `createAppRoute` for links or pass its result to `navigateToDashboardRoute` for events (L319–385).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s general preview character restriction appeared inconsistent with its optional and camelCase parameter examples (L93–104). On December 29, 2026, the guide distinguishes static segments from parameter names, retains `?` for optional parameters, explicitly shows camelCase corrections and documents wildcard placement and validation errors (L93–113). This resolves the earlier documentation ambiguity. November 7 permitted a shared `FullPageView` around `AppRouter` (L172). December 29 instructs developers to render required root components per route because layouts such as `FullPageView` cannot be nested (L181–204). Both captures require SDK `9.2.1` or later to add the full-page viewport to an existing app and reserve URL synchronization for that viewport while allowing other views to link into it (November 7 L17–22, L372–381, December 29 L17–22, L376–385). The captures establish revised guidance without establishing a runtime rollout.

Approved in the independent source review.

## S3109 · Create recipients

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-recipient-creation.md` → `raw/stripe-global-payouts-recipient-creation-2026-12-29.md`.

**For Create recipients, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create the person or business as a recipient before sending a Stripe Global Payouts payout. The December 29, 2026 guide offers hosted or self-managed collection. In the Dashboard, enter email and country, then confirm no information remains due and at least one method is enabled. Dashboard creation supports only bank accounts and crypto wallets. Pay via email is domestic only and unavailable in the EU (lines 9–25, 33–61). For the API, sandbox secret keys work in sandbox. Live mode requires a limited-permission secret key with all five listed permissions. Create a v2 `Account` with `identity.country`, `identity.entity_type`, `contact_email`, `display_name` and `configuration.recipient.capabilities`. Set `requested` to `true` for the intended methods or rails. Examples use `2026-10-28.endive` (lines 67–102, 129–135). Check recipient country and any sender restrictions. Crypto wallet payouts are limited to US senders outside New York, and Pix covers BRL in Brazil (lines 150–158). Hosted form submission can precede verification. Before sending, confirm the relevant capability is `active` and a matching payout method is attached (lines 350–356).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe specified a restricted live API key. On December 29, 2026, it described a limited-permission secret key and directed readers to the Money movement template **Send payouts to recipients**. Check the template or custom key and add missing permissions before creation. Both captures exclude full-access live keys and list the same five permissions (November 7 lines 67–75, December 29 lines 67–77). The November table listed six bank rails and only debit cards in the second table despite mentioning wallets. December adds US `bank_accounts.rtp`, Eurozone `bank_accounts.sepa_instant`, `crypto_wallets` for stablecoin payouts by US senders outside New York and `pix` for BRL in Brazil under `configuration.recipient.capabilities` (November 7 lines 135–152, December 29 lines 137–158). These are documentation changes, with no rollout date established. December’s overview omits sending a Dashboard link yourself, but both detailed procedures retain it (both dates lines 15, 33–38). Both use `2026-10-28.endive` examples and require an active capability plus an attached matching method before sending funds (November 7 lines 344–359, December 29 lines 350–365).

Approved in the independent source review.

## S4292 · Balance summary report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-balance.md` → `raw/stripe-reports-balance-2026-12-29.md`.

**For Balance summary report, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Balance summary to reconcile the starting balance plus net activity less payouts for a selected period in settlement currency. Use Payout reconciliation to match automatic payouts to transactions across periods (December 29, 2026, L9–11, L43–46, L204–210). Itemized PDFs include the first 5,000 activity rows, and India-based accounts cannot export PDFs. Export the relevant section as CSV for all itemized rows. The Balance summary section provides only a summary CSV (L19–31). Dashboard reports cover complete days, with complete data due by noon the following day in the selected time zone. Use the Reporting API for partial days (L225–231).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the itemized activity table identified Link payments with `is_link` and listed no funding source group (L61–65, L121–124). On December 29, 2026, it also documents the optional `link_funding_source_group` for applicable Link payments. The report ID remains `balance_change_from_activity.itemized.7`, and `is_link` remains available in the table (L61–65, L121–125). Both captures retain the 5,000-row itemized PDF limit and direct readers to CSV for all itemized rows (November 7 and December 29, L23).

Approved in the independent source review.

## S4755 · Stripe Reader S700/S710

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-s700-s710.md` → `raw/stripe-terminal-readers-stripe-reader-s700-s710-2026-12-29.md`.

**For Stripe Reader S700/S710, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose how to connect the Stripe Reader S700/S710 to your POS and keep its software ready for payments. Stripe recommends server-driven integration if the POS runs on a separate device and you do not need offline card collection. The JavaScript, iOS, Android and React Native SDKs are also compatible. Ethernet requires the optional hub, and only the S710 lists 4G/LTE (2026-12-29 L12–16, L397–398). Open Settings, enter the admin passcode and select Diagnostics to check versions and Stripe connectivity. Stripe says this test must pass for payments and updates. Leave the reader on, idle and powered for midnight updates in its assigned location’s time zone, or reboot to check manually. A missed required update can prevent payment acceptance (2026-12-29 L49–68, L90–102).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the regional table listed reader app `2.46.4.0` and firmware `1.00.08.01` (L108–119). On 2026-12-29 it listed app `2.47.4.0` and firmware `1.00.09.00` with the same regional configurations and ROM `2.2.24.1002` (L108–119). The app entry dated 2026-11-16 adds fixes for wrapping long payment amounts, inaccurate progress between `Verifying updates` and `Applying updates`, and a possible splash-screen crash (2026-12-29 L123–128). Integration recommendations and update instructions stayed the same (both captures L12–16, L94–102). Both firmware histories end at `1.00.07.00` dated 2026-09-08, leaving the two newer firmware release dates unresolved (2026-11-07 L357–365, 2026-12-29 L364–372).

Approved in the independent source review.

## S4255 · Customer account evaluations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-customer-evaluation.md` → `raw/stripe-radar-customer-account-evaluations-2026-12-29.md`.

**For Customer account evaluations, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s v2 Account Evaluations API to assess multi-account abuse at registration (`user_multi_accounting`) or account sharing at login (`user_account_sharing`) before collecting payment information. The December 29, 2026 guide specifies any Radar plan for sandbox use and Radar Pro or a Radar Pro trial for live use. Capture a Radar Session close to the attempt and send its ID to the server. If creation fails or times out, the user’s IP can substitute with less device information (lines 7–28, 57–69, 223–255). The `2026-12-16.preview` examples use a v1 Customer or customer-configured v2 Account. If neither can be created at registration, supply `account_details.data.contact_email` and the current registration attempt with `client_details` for multi-accounting. Login sharing requires an identified customer (lines 73–127, 148–202, 276–282). Both scores arrive inline. Use business rules to allow, restrict or block, then report the actual decision through the matching `AccountActivity` with the returned `account_evaluation` ID to link the feedback. Reuse the customer identity for later payments. Evaluations can be retrieved for up to 180 days from evaluation creation (lines 15–17, 266–274, 312–368, 380–382).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 documented up to 90 days of retrieval, Stripe.js capture and an entityless registration or login attempt. Its `2026-10-28.preview` examples showed a Customer ID and a registration decision referencing the evaluation (lines 15, 57–59, 101–157, 178–184, 214–234). December 29, 2026 documents up to 180 days from evaluation creation, Radar.js for web and Stripe SDKs for native apps. Its `2026-12-16.preview` examples show both v1 Customers and customer-configured v2 Accounts. Email alone is now explicitly limited to registration multi-accounting with the current attempt and client details. Login sharing needs an object ID. The guide also explains that a decision submitted with `account_details` but without `account_evaluation` remains unlinked, and maps later PaymentIntents to `customer` or `customer_account` (lines 57–69, 73–127, 148–202, 276–282, 318–356, 366–368, 380–382). December adds Better Auth guidance and Sigma coverage for v2 requests referencing a v1 Customer (lines 384–388, 420–430). Both guides retain the same sandbox and live plan conditions, synchronous scoring, risk bands and business responsibility for access decisions (November lines 11, 48–52, 157–176 and December lines 11–17, 257–274).

Approved in the independent source review.

## S4305 · Tax report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-report-types-tax.md` → `raw/stripe-reports-report-types-tax-2026-12-29.md`.

**For Tax report, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Tax report to export calculated and charged tax. Choose `tax.itemized_export.1` for line-item and jurisdiction details, `tax.summarized_export.1` for totals grouped by jurisdiction and level, or `tax.transactions.itemized.2` for Connect platform line items. Supply `interval_start` and `interval_end` for every run. All three accept `timezone`, `decimal_separator` and `columns`, the only optional parameters listed for Connect. A restricted API key needs **Tax Transaction Reports** permission to create and retrieve runs. (December 29, 2026, L9–19, L21–28, L54–56, L99–116, L132–154, L176–178)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the optional `taxability_reason` column in `tax.itemized_export.1` listed possible values through `merchant_override_nontaxable` (L21–25, L91). On December 29, 2026, the list also included `direct_payment_exempt`, `legacy_contract_exempt`, `mpu_taxable_basis_reduced` and `mpu_taxable_basis_exempt` (L21–25, L91). Both captures retained the same three report IDs, run parameters, CSV defaults and restricted-key permission. The Connect schema continued to describe `taxability_reason` without enumerating values (both dates, L15–19, L21–174, especially L170, and L176–178). The documentation change does not establish when Stripe began returning those values.

Approved in the independent source review.

## S2702 · Connect margin reports

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-connect-margin-reports.md` → `raw/stripe-connect-margin-reports-2026-12-29.md`.

**For Connect margin reports, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Connect margin reports to calculate margins where the platform is responsible for pricing and fees. In the live Dashboard, select the month and download the report seven days after month-end. Administrator, Analyst, Data Migration Specialist, Developer, Tax Analyst and View only are the listed roles. Use Summary for platform net revenue plus net fees and Connected Account for account profitability. Transaction omits non-transactional revenue and fees. Add signed fees to revenue for account or transaction margin (December 29, 2026, lines 7–9, 25–50, 76–82, 118–120, 175–181). Eligible charge categories include Connect direct charges with platform application fees and destination charges with application fees or `transfer_data[amount]`, with or without `on_behalf_of`. The guide includes Instant Payouts application and Stripe fees, and Account Debits in both aggregate reports. It excludes failed charges, separate charges and transfers, platform direct charges and direct charges where the connected account bears fees, initiates the charge or is disconnected at report generation. Connected Account excludes deleted or disconnected accounts. Disconnection can affect Summary (December 29, 2026, lines 56–70, 114–118). Stripe attributes charges to the originating event month. The report normalizes all values to USD using the exchange rate at the time of each activity. Network costs can change up to two months after the transaction (December 29, 2026, lines 19–23, 54, 72).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s data section required explicit application fees despite the broader platform support list and report tables. On December 29, 2026, it removes that restriction and expressly covers destination charges using `transfer_data[amount]`, with or without `on_behalf_of`, and Account Debits in Summary and Connected Account. Direct charges still require platform application fees (November 7, lines 13–17, 54–61, 102–106, 145–149, December 29, lines 13–17, 54–61). For Transaction, November described `transfer_reversal_amount` as going back to the connected account and the refund fee fields as refunded processing fees and related tax. December describes the reversal as returning funds from the connected account to the platform, `stripe_refund_fees_subtotal_amount` as fees attributable to refunds excluding tax, and `stripe_refund_fees_tax_amount` as their tax (November 7, lines 209–220, December 29, lines 205–214). Both guides retain live-only monthly downloads seven days after month-end, the same six roles and three report levels, and possible network cost revisions for up to two months (lines 19–50 in both captures). These are documented clarifications with no established rollout date.

Approved in the independent source review.

## S2907 · Cloud storage file organization

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization.md` → `raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-12-29.md`.

**For Cloud storage file organization, what is the concrete task and what limits, prerequisites or decision points affect it?**

To verify a Stripe Data Pipeline cloud storage load, use `livemode` for production or `testmode` for testing, including sandboxes, and look up the table’s SUCCESS file (December 29, 2026, lines 9–11). Check `coreapi_SUCCESS` or `connect-coreapi_SUCCESS` for the run date after the corresponding listed group finishes loading. Both groups refresh every 3 hours and have a 12-hour freshness requirement (lines 15–134, 138–247). For derived tables, check the mapped marker and consult the data freshness guide for each table’s cadence and maximum delay. The 6-hour and 24-hour intervals are examples (lines 249–287).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For both API-backed groups, the documented refresh interval fell from 6 hours on November 7, 2026 to 3 hours on December 29, 2026. The 12-hour freshness requirement and generation of each group’s SUCCESS file after loading for each run date stayed the same (lines 15 and 138 in both captures). November 7 described daily derived refreshes and freshness requirements of 28 to over 100 hours. December 29 gives 6 and 24 hours as example refresh intervals and directs readers to table-specific cadence and maximum delay (line 251 in both captures). The environment directories and table-to-marker mappings stayed the same (lines 9–11, 17–134, 140–247 and 253–287 in both captures).

Approved in the independent source review.

## S4779 · Fund your financial account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-add-funds.md` → `raw/stripe-treasury-add-funds-2026-12-29.md`.

**For Fund your financial account, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how an administrator funds a business’s financial account. Choose a source by business location and a currency by business and representative location. EU legal entities are listed for USD, GBP and EUR only (L13–L24, L323–L336). The first transfer of settled payments takes 7–14 days after the first successful live payment, depending on industry, country and risk. Subsequent transfers are instant. Recurring payments balance transfers require automatic payouts (L26–L28, L79–L91). A business eligible for a stablecoin balance can fund it from its own crypto wallet. Use the address matching the selected network and send USDC.e on Tempo or USDC on other supported networks. Fiat requires separate conversion (L93–L108). Initiate a push at your bank with matching identification and contact details or a nonrecurring pull through Stripe from a verified bank account. US ACH debit limits are USD 50,000 per transfer and USD 100,000 per rolling seven days, potentially higher by account. For UK Bacs Direct Debit, contact a Stripe representative to confirm eligibility and request private preview access (L110–L123, L180–L203). Confirm completion in financial account transactions. `bank_debit_succeeded` indicates bank confirmation, while `available` indicates usable funds. A return can occur days after initial success (L269–L288, L290–L313).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s currency table had no separate EU entry (L325–L335). On December 29, 2026, it explicitly marked USD, GBP and EUR supported and USDC and AUD unsupported for EU legal entities (L325–L336). This establishes a documentation change without dating a rollout. December also adds an Invoicing Lite route for collecting customer payments (both captures L7–L15). The v2 examples changed from `2026-10-28.preview` to `2026-12-16.preview`, with revised ID placeholders and the same illustrated request fields (both captures L49–L72, L135–L151, L240–L258, L302–L310). Both guides require administrator access, list the same four funding sources and retain the verified-account, nonrecurring bank pull rules. US ACH debit limits remain USD 50,000 per transfer and USD 100,000 per rolling seven days, subject to higher account limits. UK Bacs remains a private preview requiring contact with a Stripe representative to confirm eligibility and request access (both captures L15–L24, L180–L192).

Approved in the independent source review.

## S4545 · UI Extension SDK API reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-reference-extensions-sdk-api.md` → `raw/stripe-stripe-apps-reference-extensions-sdk-api-2026-12-29.md`.

**For UI Extension SDK API reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Stripe Apps UI Extension SDK to determine which Dashboard view is rendering and whether the extension can read a current object. In the December 29, 2026 reference, a drawer gets the page’s `viewportID` only if the app defines a view there. Otherwise it gets `stripe.dashboard.drawer.default`. Read the object ID and type on supported details pages. `objectContext` is `null` on list and overview pages, in the default drawer and in full-page and settings views (L48–77). For a full-page URL, use `useAppRoute` and `useSearchParam`. `environment.queryParams` describes parameters passed through route descriptors or deep links (L56, L79).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described `viewportID` generically and explained object ID and type for `ObjectView` (L48–59). On December 29, 2026, Stripe clarified when drawers fall back to `stripe.dashboard.drawer.default`, when `objectContext` is `null`, and which fixed viewport IDs full-page and settings views receive. It also directed full-page developers to `useAppRoute` and `useSearchParam` for URL data (L48–79). Both captures documented `live` and `test` API modes, manifest constants and removal of `app_` from incoming parameter names (November 7 L55–59, December 29 L54–56). The added guidance establishes a documentation change, without dating a runtime change.

Approved in the independent source review.

## S2756 · Remediate missing tax information (non-US)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-platform-tax-reporting-missing-information.md` → `raw/stripe-connect-platform-tax-reporting-missing-information-2026-12-29.md`.

**For Remediate missing tax information (non-US), what is the concrete task and what limits, prerequisites or decision points affect it?**

For non-US platform tax reporting in the December 29, 2026 private-preview guide, find sellers who meet the reporting volume threshold but lack required information. Stripe excludes them from generated reports. Open **Needs attention**, review **Payee details**, then use the CSV export’s `needs_attention_reasons` row to identify what to supply. The platform must supply the missing information before Stripe marks the seller `Ready` and includes them in subsequent reports. The guide gives no threshold amount (lines 9–21). For Canada, the Netherlands and the UK, check `resident_country_codes` and use `NOTIN` only with `tin_unknown=true`, which is unavailable with multiple TINs. Canada and the Netherlands require a residence-country TIN unless unknown, and Canada requires a reason for an unknown TIN (lines 29–35, 78). In Australia, individual sellers need a last name of at most 40 characters and an 11-digit ABN for ride sourcing. Entities need exactly one ABN or one foreign non-AU TIN (lines 94–107). Australia also requires at least one financial account, allows up to five each of domestic, international and online accounts, and requires a financial account reference per transaction. Gross income, fees and the listed GST amounts cannot exceed 13 digits in cents (lines 136–140, 160–167).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 non-US guide listed `resident_country_code` for Canada, the Netherlands and the UK. The December 29, 2026 guide lists `resident_country_codes`. Both require a resident country and describe the same country-code check. The changed label does not establish a change in accepted value count (both captures, lines 29–30). For Australia, the November 7 last-name reason said 200 while the explanation specified 40 characters (lines 100–101). On December 29 both specify 40 characters, resolving the documentation conflict (lines 94–95). Both private-preview captures direct platforms to the CSV export for detailed reasons and say Stripe excludes qualifying sellers with missing information until the platform supplies it, then marks them `Ready` for subsequent reports (both captures, lines 9–21).

Approved in the independent source review.

## S4748 · BBPOS WisePOS E

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-bbpos-wisepos-e.md` → `raw/stripe-terminal-readers-bbpos-wisepos-e-2026-12-29.md`.

**For BBPOS WisePOS E, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the BBPOS WisePOS E countertop reader with a Stripe Terminal app. Stripe recommends its server-driven API integration and also lists JavaScript, iOS, Android and React Native SDKs. The `HKSG` firmware row does not establish Hong Kong deployment because the device banner omits HK (December 29, 2026, lines 8–14 and 128–136). Open Settings with the admin passcode and select Diagnostics to check installed versions and Stripe connectivity. A failed Stripe connectivity test blocks payments and updates. For docked Ethernet trouble, connect both cables before inserting the reader, then retry docking (lines 73–112 and 120–122). Leave the reader on and powered for idle updates at midnight in the assigned location’s time zone. It restarts daily at midnight and disconnects from the POS app each morning. Reboot to check for updates manually. Missing a required update can prevent payment acceptance (lines 114–118).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 table lists WisePOS E app `2.46.4.0` and firmware `5.01.06.01` (AU `5.01.06.01.eftpos`), with the changelog ending at October 20 (lines 128–142). The December 29, 2026 table lists app `2.47.4.0` and firmware `5.01.07.00` (AU `5.01.07.00.eftpos`). The added November 16 release makes long amounts shrink to fit, corrects progress reporting between `Verifying updates` and `Applying updates`, and fixes a splash-screen loading error that could crash the app (lines 128–145). Both captures retain ROM `1.8.9.4`, the same regional configurations and 24-market banner, the server-driven recommendation, the Stripe connectivity prerequisite and midnight update guidance (both dates, lines 8–14, 73–118 and 128–136). The tables describe documented versions. Check Diagnostics for the version installed on a particular reader (both dates, line 122).

Approved in the independent source review.

## S3106 · Manage payouts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-manage-payouts.md` → `raw/stripe-global-payouts-manage-payouts-2026-12-29.md`.

**For Manage payouts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Dashboard Payouts or retrieve the `PayoutIntent` and follow `latest_payout.outbound_payment` to inspect the latest attempt. Sandbox secret keys work. Live requests require a limited-permission key with all five listed permissions. The December 29, 2026 examples use `2026-12-16.preview` (lines 11–54). A held attempt remains `processing` with funds reserved, typically for up to 2 business days of review. Contact Support before retrying after review rejection (lines 113–125). Cancel a `pending` or `requires_action` intent, or a processing intent only while its attempt remains cancelable. A directly created `OutboundPayment` requires `processing` and `cancelable=true`. Eligibility can lapse, and `canceled` confirms success (lines 219–235). Posting does not confirm recipient receipt. Share an available trace ID for the recipient’s bank to investigate (lines 65, 129–147). After posting, request Support reversal for US domestic ACH or Fedwire within 24 hours of creation. Success is uncertain. US domestic RTP, UK domestic FPS, cross-border and crypto payouts are ineligible (lines 237–246).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe specified a restricted live key and described Transaction filters by movement type and created or posted date. The example already used `financial_account` and specified `2026-10-28.preview` (lines 11–19, 163–175). On December 29, 2026, Stripe directs readers to the **Send payouts to recipients** template or a custom limited-permission key and to add missing permissions before creation. Sandbox key support, the live full-access key exclusion and the five permissions remain unchanged (lines 11–21). The revised Transaction list names `financial_account`, `flow` for a specific movement ID and `created`. It omits posted date, and examples use `2026-12-16.preview`. These edits do not establish a runtime change (lines 161–175). December explicitly excludes US domestic RTP and crypto from reversal. Both captures allow a nonguaranteed Support reversal request for posted US domestic ACH or Fedwire within 24 hours of creation and exclude UK domestic FPS and cross-border payouts (November 7 lines 238–245, December 29 lines 237–246).

Approved in the independent source review.

## S4844 · Received debits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-treasury-connect-moving-money-received-debits.md` → `raw/stripe-treasury-connect-moving-money-received-debits-2026-12-29.md`.

**For Received debits, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 guide to control third-party pulls from connected accounts, monitor `ReceivedDebit` outcomes and challenge successful debits. The guide uses `2026-12-16.preview` examples. Request US ACH access and contact support for UK Bacs or Eurozone-only SEPA access. Request `money_manager.capabilities.received_debits.bank_accounts` and meet Stripe’s requirements (L14–L39). US ACH public preview defaults to enabled with optional mandates on `storage` accounts. Requiring mandates rejects unmatched pulls, while disabling ACH blocks all external ACH pulls. Match the 10-character alphanumeric Company ID and financial address. A configured mandate limit takes precedence over the account limit, then the 50,000 USD default applies. Set limits in integer cents up to 500,000 USD per debit (L29–L92). For private-preview Bacs and SEPA, cancel the mandate to stop future pulls and reject still-cancelable debits. `pending_cancellation` precedes confirmation by `spending_mandate.canceled` (L146–L156, L171–L189). For successful ACH or SEPA debits, file at most one full-amount `Dispute` per debit. Bacs GBP disputes require support for initiation and use legacy `DebitDispute` tracking. ACH requires an explanation and one of six reasons. The deadline is 9:45 pm ET on the last US business day on or before calendar day 60 after success for PPD, TEL, WEB or POS, and on the first US business day after success for CIE or IAT. For CCD or CTX, file before that first-business-day cutoff in sandboxes. Live mode also allows slower late claims without a deadline. SEPA accepts only `other` without an explanation through 22:00 UTC on day 56 after collection. Afterward contact support for unauthorized debits up to 13 months after collection (L279–L313). Verify webhook signatures. `dispute.won` follows the posted credit and `DisputeAdjustment` (L403–L429).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s `2026-10-28.preview` examples showed GB `ReceivedDebitMandate` calls with `Stripe-Account`. The guide described a one-day pre-scheduling cancellation window, a UK `received_debit_mandate` filter and `DebitDispute` creation within `dispute_details.dispute_window_closes_at` (L26–L43, L67–L84, L183–L210). On December 29, 2026, `2026-12-16.preview` examples show `SpendingMandate` calls with `Stripe-Context`. The guide adds public-preview US ACH controls and private-preview Bacs and SEPA mandate receipt, uses the `spending_mandate` filter and limits cancellation protection to still-cancelable associated debits without restating the one-day window (L29–L39, L86–L100, L146–L189, L268–L276). December documents one full-amount `Dispute` per successful ACH or SEPA debit. ACH timing depends on the SEC code. For CCD or CTX, live late claims have no deadline but take longer to resolve. Sandboxes require filing before the early-return cutoff of 9:45 pm ET on the first US business day after success. SEPA’s API deadline is 22:00 UTC on day 56 after collection. Afterward, contact support for unauthorized debits up to 13 months after collection (December L279–L313). Bacs GBP still requires support, with legacy `DebitDispute` tracking specified in December (November L194–L210, December L279–L313, L427–L429). Both captures require the connected-account bank debit capability for ACH and Bacs, prohibit API creation of live third-party direct debits and describe sandbox `accepted` as simulation acceptance (November L22–L24, L235–L265, December L25–L27, L361–L401).

Approved in the independent source review.

## S4843 · Transfer money between same-owner accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-treasury-connect-moving-money-out-of-outbound-transfers.md` → `raw/stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-12-29.md`.

**For Transfer money between same-owner accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe v2 `OutboundTransfer` to move funds from a financial account to another financial account or external bank account owned by the same entity. For different owners’ financial accounts, use `OutboundPayment`. Omit `Stripe-Context` for two platform-owned financial accounts (December 29, 2026, L5–L11, L42–L65). A financial address is required, plus a payout method for a connected account’s own bank account (L68–L74, L164–L168). For GBP Faster Payments, initiate GB Confirmation of Payee and acknowledge if needed. For the listed EUR private-preview markets, perform intra-EU Verification of Payee and acknowledge partial matches or mismatches before transferring (L13–L29, L170–L213, L343–L408). In the US USD private preview, add the bank account through a recipient `OutboundSetupIntent`. ACH uses `bank_accounts.local` and typically takes 2–3 business days. Wire lists `bank_accounts.fedwire`, with `delivery_options.bank_account` set to `wire` in the `2026-12-16.preview` example. The table estimates one business day for wire arrival, while the instructions describe typical same-business-day completion (L31–L40, L410–L469).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe’s November 7, 2026 US USD private-preview table listed `bank_accounts.wire` and its wire transfer example used `2026-10-28.preview` (L31–L39, L440–L464). On December 29, 2026, the table listed `bank_accounts.fedwire` and the example used `2026-12-16.preview` (L31–L39, L440–L464). Both captures kept `delivery_options.bank_account` set to `wire`, made the Fedwire routing number optional and described automatic FedWire or CHIPS routing. Both estimated one business day in the table and typical same-business-day completion in the instructions (L39, L242–L252, L440–L469 in each). The documented capability changed, but the captures establish no mandatory API migration or live rollout.

Approved in the independent source review.

## S4266 · Radar risk signals for any payment processor

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-multiprocessor.md` → `raw/stripe-radar-multiprocessor-2026-12-29.md`.

**For Radar risk signals for any payment processor, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `POST /v1/radar/payment_evaluations` to obtain risk signals and `recommended_action` at any payment stage. The business server separately transacts with the third-party processor. Request API access and additional capabilities as needed. For non-Stripe payments, supply customer email, a Radar Session or separately approved direct device details, and payment method details. Tokenized methods include cards and private-preview `us_bank_account` through Financial Connections. Masked and raw cards require separate approval. Masked cards return only `fraudulent_payment`, and raw cards require PCI DSS compliance. The guide specifies SAQ D for API creation of a `PaymentMethod` (2026-12-29 lines 7–9, 57–92, 99–139). Only `fraudulent_payment` returns by default. Include it when selecting additional `requested_signals` as illustrated by the `2026-11-18.preview` card example. `bot` requires Radar Pro and a Radar Session. Private-preview `bank_initiated_return` predicts payment return without establishing fraud. Optional Radar Pro card name verification can be absent or `unavailable`. Neither a verification error nor `unavailable` supplies a payment decision. Elevated and high `fraudulent_payment` risk start at 65 and 75 respectively. Stripe recommends blocking at 75 or above (lines 11–55, 155–185). If Stripe subsequently processes the payment, both evaluations are billed by default and can differ. To avoid the second evaluation, set `skip_radar=true` under `radar_options.payment_evaluation_options` at `PaymentIntent` confirmation and supply the prior evaluation IDs for that payment. The `2026-07-29.preview` example shows this route. Complex flows allow up to five evaluations or `skip_radar=false`. IDs associated with another payment cannot be reused (lines 193–208).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide described `fraudulent_payment` as the default alongside `fraudulent_dispute` and `early_fraud_warning`, listed tokenized cards and used above 65 and above 75 for elevated and high risk (lines 11–21, 41–48, 121–127). The 2026-12-29 guide explicitly says only `fraudulent_payment` returns by default and requires it in `requested_signals` when requesting more. Its `2026-11-18.preview` card example adds `bot` and `card_testing`. `bot` requires Radar Pro and a Radar Session. The guide also documents private-preview `us_bank_account` through Financial Connections and private-preview `bank_initiated_return`, which predicts a return without establishing fraud. Radar Pro card evaluations can include optional name verification without extra parameters. Verification errors return `unavailable` without failing evaluation or recommending a payment decision (lines 11–55, 73–82, 155–177). December explicitly includes 65 and 75 in the respective risk categories. Both dates recommend blocking at 75 or above, require separate approval for masked cards, raw cards and direct client signals, limit masked cards to `fraudulent_payment`, and describe two billed evaluations by default when Stripe later processes the payment. Both retain the `2026-07-29.preview` confirmation example for same-payment reuse and the five-evaluation limit (2026-11-07 lines 45–47, 125, 135–150 and 2026-12-29 lines 79–81, 183, 193–208).

Approved in the independent source review.

## S4557 · Upgrade Stripe's UI extension SDK

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-upgrade-stripes-ui-extension-sdk.md` → `raw/stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-12-29.md`.

**For Upgrade Stripe's UI extension SDK, what is the concrete task and what limits, prerequisites or decision points affect it?**

To upgrade a Stripe App to `@stripe/ui-extension-sdk` v9, Stripe recommends updating the CLI plugin first with `stripe plugin upgrade apps`. Review component appearance and resolve invalid prop values flagged by TypeScript because runtime validation can crash the app. Remove `onKeyPress` from `TextArea` and `TextField`, and handle the value directly in `DateField.onChange`. For 9.5.0, move `ListPage` from `@stripe/ui-extension-sdk/ui/experimental` to `@stripe/ui-extension-sdk/ui` without changing existing props or behavior. (December 29, 2026, L11–30, L34–42, L46–49, L98, L107–115)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide covered releases through 9.4.0 and listed `ListPage` under the experimental path in 9.2.0 (L35–43, L47–53, L59–65). The December 29, 2026 guide documents its move to stable `@stripe/ui-extension-sdk/ui` in 9.5.0, adds `ListPage` options and records a Dashboard fix for `stripeApiFetch` calls using API paths (L34–42, L46–59). Both captures retain the CLI recommendation, v9 validation warning and visual review guidance (L11–19 in both). The December `TextField` table replaces November’s unspecified `onChange` signature change with the `onKeyPress` removal already documented in both 9.0.0 entries. This wording change does not establish a callback reversal (November 7 L31, L99, December 29 L30, L113).

Approved in the independent source review.

## S2913 · Run a report from the Reports v2 API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-api-reports.md` → `raw/stripe-data-api-reports-2026-12-29.md`.

**For Run a report from the Reports v2 API, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide uses `2026-10-28.preview` examples. Grant `data_reports_read` on a restricted key, inspect the available template and create a `ReportRun` by ID or name with accepted parameters. Use a query run for your own SQL (lines 9–17, 37–40, 62–68 and 100–120). With an Organization API key, set `Stripe-Context` to the direct account or, for a supported `connected_account` parameter, its owning platform. For multi-account reports, omit context and select granularity when both concatenation and aggregation are supported (lines 221–289). Check for cached success before waiting. Retrieve the run after a verified success or failure webhook, or poll for `succeeded`, `failed` or `canceled`. Read `status_details` on failure. On success, download the file or request inline rows. Download URLs last five minutes and runs and results expire after 90 days (lines 102, 124–128 and 165–196). Per account or organization, live mode allows five creates per second and 50 running jobs, versus one per second and 10 running jobs in a sandbox. Global throttling can also return `429`. Use exponential backoff for throttling, but wait for the stated reset time if `report_run_egress_limit_exceeded` occurs. Report and query runs share 50 GB per day and 100 GB per week. Each result file is capped at 5 GB (lines 296–303).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Reports v2 guide advised exponential backoff for `429` responses from creation-rate, concurrency or global throttling and listed no shared result data quota (lines 289–300). On December 29, 2026, it additionally documents 50 GB per day and 100 GB per week shared with query runs. Reaching either limit makes `ReportRun` creation return `429` with `report_run_egress_limit_exceeded` until the reset time in the error message. Earlier retries fail (lines 299–303). Both captures show `2026-10-28.preview`, five creates per second and 50 running jobs in live mode versus one per second and 10 running jobs in a sandbox per account or organization, a 5 GB file cap, 90-day retention after completion and five-minute download URLs (November 7, lines 35–38 and 294–300, December 29, lines 37–40 and 296–303). The captures establish a documentation change without dating enforcement.

Approved in the independent source review.

## S3115 · Send payouts with stablecoins

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-send-money-stablecoins.md` → `raw/stripe-global-payouts-send-money-stablecoins-2026-12-29.md`.

**For Send payouts with stablecoins, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide covers US businesses paying recipients from a Treasury financial account. Public preview wallet payouts exclude New York businesses, which can request access or notification. Fund from USD, USDC or OUSD and send USDC or OUSD over a supported network to a listed recipient market. Verify the wallet address, asset and network before sending because unsupported deposits might be unrecoverable (lines 9–47, 78–84, 124–127, 160–324). For the wallet API, use `2026-12-16.preview`, currency minor units and a limited-permission live secret key. Provide the recipient’s name and address, confirm asynchronous `crypto_wallets` activation and select an eligible wallet. Choose `PayoutIntent` for managed attempts or `OutboundPayment` for caller-managed retries. Monitor the chosen API’s events and distinguish `posted` from final wallet receipt (lines 90–154). The separate private preview bank route requires account access and destination support. Stripe converts stablecoins during the Dashboard payout, with the final exchange rate and bank delivery timing subject to variation (lines 326–448).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 Stripe listed USD and USDC wallet funding and `2026-10-28.preview`. On December 29, 2026 it added OUSD to funding and to `OutboundPayment` fields `amount.currency` and `from.currency`, while `to.currency` remained `usdc` or `ousd`. The walkthrough moved to `2026-12-16.preview` and added live key template instructions with the same five permissions and minor-unit convention (November 7 lines 20, 89–110, December 29 lines 20, 101–124). The existing wallet check now includes exchanges and explicitly warns that unsupported deposits might be unrecoverable (November 7 lines 41, 72, December 29 lines 45–47, 78–84). November’s shared minimum webhook list included `.created`. December directs `PayoutIntent` users to its own event guide and lists `.posted`, `.failed`, `.returned` and `.under_review` as the `OutboundPayment` minimum, plus `.canceled` if canceling. `.created` and `.updated` are optional. Both captures instruct readers to verify signatures and retrieve complete resources for thin events (November 7 lines 131–138, December 29 lines 145–154). The private preview bank guide replaces currency and network mappings with destination countries and regions. Account access, recipient country and exchange-rate caveats remain unchanged (November 7 lines 310–346, December 29 lines 326–418).

Approved in the independent source review.

## S4246 · Account fraud prevention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-account-fraud-prevention.md` → `raw/stripe-radar-account-fraud-prevention-2026-12-29.md`.

**For Account fraud prevention, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide directs Connect platforms to investigate connected accounts in the **Radar rule match** queue or Radar **Reviews** tab. Viewing and acting on reviews requires the Connect Risk Analyst, Administrator or Super Administrator role (L51–53, L59–73, L166–168). The platform can dismiss a rule-specific review temporarily, request verification through Stripe Identity, pause activity, set reserves or reject the account for confirmed fraud, credit or terms-of-service risk (L102–126, L150–164). Rejection stops payment acceptance and outgoing funds by default. Clear **Pause payouts** at rejection to permit withdrawal of the remaining balance subject to other payout restrictions. Refresh after **Reject account** to confirm status. **Unreject account** removes only the platform’s rejection, leaving Stripe restrictions and outstanding verification requirements in place (L128–148). Separately, private-preview Treasury rules allow blocking or review with an optional hold. Review alone does not automatically block processing (L44–47, L55–57).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described connected account rejection as permanent, with optional payout disabling and reversal through Stripe Support. The guide used `fraud_card_casher` and `fraud_card_tester` (L124–144). On December 29, 2026, Stripe documents whole-account rejection, continued access to update account information and a default payout pause that the platform can clear at rejection for remaining-balance withdrawals subject to other restrictions. **Unreject account** reverses only the platform’s rejection. Stripe restrictions and outstanding verification requirements remain. The corresponding reasons are `fraud_payment_method_casher` and `fraud_payment_method_tester` (L124–148). Private-preview Treasury review gained an optional hold in the documentation. Both captures retain **Block** and warn that a review match can still process normally (November 7 and December 29, L44–47, L55–57). Connected account rules still allow review alone or review with a payout pause (both dates, L39–42).

Approved in the independent source review.

## S4747 · BBPOS WisePad 3

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-bbpos-wisepad3.md` → `raw/stripe-terminal-readers-bbpos-wisepad3-2026-12-29.md`.

**For BBPOS WisePad 3, what is the concrete task and what limits, prerequisites or decision points affect it?**

Connect the BBPOS WisePad 3 handheld reader to the Stripe Terminal SDK on a mobile device using Bluetooth Low Energy with the iOS, Android or React Native SDK. USB requires Android. The reader has a display and PIN pad for PIN-authenticated transactions. Check `deviceSoftwareVersion` on iOS or `softwareVersion` on Android against the regional firmware, configuration and key string (2026-12-29, lines 10–41). The reference gives no rule for choosing between overlapping DE or CH rows. Mexico appears in the software, configuration and key tables but is absent from the 37-country banner, so availability there remains unresolved (2026-12-29, lines 8, 26–28, 35, 41, 138 and 148). Accessory designers must review and accept the Terminal Design File License Agreement before downloading `.STP` files (2026-12-29, lines 150–154).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 country table listed `4.01.07.00` throughout, although the changelog already listed `4.01.08.01` dated 2026-10-21 (lines 21–41 and 51–54). By 2026-12-29, all 19 regional rows matched the newest changelog entry, `4.01.09.00`, released 2026-11-16 for general bug fixes and code improvements (lines 21–41 and 51–55). Both captures retain the same 37-country banner, iOS, Android and React Native SDK compatibility, Bluetooth Low Energy and Android-only USB connections, configuration names and key suffixes (2026-11-07 and 2026-12-29, lines 8–19 and 23–41). The published versions do not establish rollout or installation on a particular reader.

Approved in the independent source review.

## S4290 · Fees report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-all-fees.md` → `raw/stripe-reports-all-fees-2026-12-29.md`.

**For Fees report, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide uses **Reports** > **All fees** to review product totals or download transaction-level fees. Data appears within 96 hours after a fee affects the balance. The guide excludes Terminal device purchases, Stripe Capital fees, Atlas fees and fees invoiced after service use (L9–17). To include later standalone fees, choose **Incurred at date** covering the transaction date, filter the itemized CSV by `incurred_by`, check `currency` and sum `amount` plus `tax` across matching rows (L19–34). For balance comparisons, use **Balance transaction date** with matching ranges. Balance summary might omit the revenue-share deduction (L42–44). For a Stripe-issued tax invoice, choose **Date** > **Invoice** and select the invoice because its accounting period can differ from the month of balance impact. Download the invoice itself from **Invoice history** if Stripe issues one for the account (L38–40, L46–52). The guide does not reconcile its exclusion with the invoice settlement fields (L11, L125–126, L169–170).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe pointed readers to the Documents page for tax invoices and described how to compare fees with balance reports (L38–44). On December 29, 2026, Stripe named **Invoice history** for downloads and added **Reports** > **All fees** > **Date** > **Invoice** for reconciling a selected Stripe tax invoice by accounting period. A calendar-month balance total can differ because it uses the date fees affected the balance (L38–52). The organization Dashboard gained a second documented route through **Organization settings** > **Plans and fees** > **Fees** alongside **Reports** > **All fees** (November 7 L46–48 and December 29 L54–59). Both captures retained **Incurred at date** for transaction attribution, **Balance transaction date** with matching ranges for balance comparisons, three organization export formats and four version 2 report schemas (November 7 L19–34, L42–44, L56–62, L79–165 and December 29 L19–34, L42–44, L67–73, L90–176).

Approved in the independent source review.

## S4536 · Add authorization flows

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-pkce-oauth-flow.md` → `raw/stripe-stripe-apps-pkce-oauth-flow-2026-12-29.md`.

**For Add authorization flows, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide shows how a Stripe Dashboard UI extension obtains a third-party OAuth token for the current user only. Create apps with Stripe and a PKCE-capable provider, build the extension and register both sandbox and live redirect URLs using the Stripe app’s `public_id` (L9–40, L98). Before an ID change, register both new URLs and retain old registrations while installed builds use them. Keep the same ID and redirect URL through code exchange. A flow started on an old build might not complete on a new one (L42–57, L114). The provider must return the exact `createOAuthState` state to the specified redirect URI before the extension can read the code and verifier for exchange. For later sessions, grant `secret_write` and store the token under the current user’s ID (L98–110, L172–182, L228–245).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 showed the example app ID directly in both redirect paths and required registration of both URLs (L24–40, L66–71, L123–126). December 29, 2026 names `public_id` and instructs developers to register both requested-ID URLs before changing IDs, keep old URLs while installed builds use them and use the same build’s ID and redirect URL through exchange. The change does not rewrite registrations or installed URLs, and cross-build completion cannot be assumed (L24–57, L70–76, L114–134). Both captures retain the sandbox `/test/` rule, current-user scope and exact state check (November 7, L38, L93–105 and December 29, L38, L98–110). The Secret Store examples changed API versions from `2026-10-28.endive` (November 7, L215, L278) to `2026-12-16.endive` (December 29, L224, L287) without documenting a new version requirement.

Approved in the independent source review.

## S4782 · Create and manage cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-cards.md` → `raw/stripe-treasury-cards-2026-12-29.md`.

**For Create and manage cards, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide describes creating physical or virtual prepaid debit cards against a business’s financial account balance in the Dashboard. Select or create a cardholder, provide shipping details for physical cards, confirm the cardholder’s agreement to the Terms of Service and activate before use. The limits are 6 physical and 20 virtual cards per cardholder and 100 total per account. Contact support if more are needed. UK contactless use requires a successful chip and PIN transaction (L9–L25, L40–L50). General per-authorization and daily spending limits are each 30,000 USD or 5,000 GBP. ATM withdrawals are capped at 1,000 USD daily and unsupported for UK-issued cards. Spending controls can also cause declines (L145–L158). Stablecoin-backed cards were in US public preview and country-specific invitation-only private preview elsewhere, with 30,000 USD per pre-authorization, 30,000 USD daily spending and 1,000 USD daily ATM limits (L169–L183).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe told readers to check SMS after a suspected fraud decline. On December 29, 2026, it told them to check SMS and email, respond about legitimacy and expect Stripe to record the first response (both L147). Both guides said that reporting an unauthorized transaction by SMS triggers deactivation and cancellation after 14 days. Replacement is automatic, but physical shipment requires address confirmation (both L82–L86, L147). December explicitly lists daily spending and requests for increases under Limitations. November already documented the same per-authorization and daily limits of 30,000 USD or 5,000 GBP and requests for adjustments under decline troubleshooting (November 7 L145–L157, December 29 L145–L158).

Approved in the independent source review.

## S3107 · Payout methods and limits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-payout-methods.md` → `raw/stripe-global-payouts-payout-methods-2026-12-29.md`.

**For Payout methods and limits, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 Global Payouts tables to match the sender and recipient countries to a method and capability. Speed and cost vary by route. For US senders, domestic RTP and eurozone SEPA Instant have expected arrival in seconds to minutes (lines 13, 27–57). Check the sending country, currency and method limits and the recipient’s country and currency limits after conversion. Use minor units in API requests. US USD RTP allows 0.01–1,000,000 USD, while instant cards allow 0.01–9,999 USD (lines 59–77). Public-preview US wallet payouts to eligible destinations have network-dependent USDC and OUSD sending and global receiving minima of 0.01–1 token, a US sending maximum of 10,000,000 tokens each and six decimal places. New York businesses are directed to request early access (lines 44, 78–81, 125–126, 236). Unlisted receiving currencies have no receiving maximum, and sending limits still apply if either receiving bound is unlisted (lines 92–96, 119–121). Chile, Ghana and Laos require at least 25,000 CLP, 300 GHS and 575,000 LAK respectively for wires, above their API minima of 500 CLP, 11 GHS and 516,000 LAK (lines 147, 163, 179).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s US Global Payouts table already listed public-preview crypto wallets but omitted domestic RTP and eurozone SEPA Instant. Its amount tables omitted stablecoin rows (lines 27–47, 68–88, 113–212). On December 29, 2026, the guide lists both additional rails with expected arrival in seconds to minutes, a US RTP range of 0.01–1,000,000 USD and USDC and OUSD limits with network-dependent minima and six-decimal API units (lines 37–44, 75–81, 125–126). December adds receiving maxima for Bangladesh, Chile, Niger and Uruguay, distinguishes API and wire minima for Chile, Ghana and Laos, and states that sending limits still apply when a receiving minimum is missing (November lines 90–212, December lines 92–121, 147, 163, 179). The Madagascar minimum stays at 132,300 MGA, but the listed API value changes from `13230000` to `132300` (November line 167, December line 185). Both captures retain the two-sided amount check, the unlisted-currency receiving maximum rule and the UK methods and sending limits (November lines 49–66, 81–94, December lines 46–63, 83–96).

Approved in the independent source review.

## S4683 · Localize API error messages

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-features-locale-config.md` → `raw/stripe-terminal-features-locale-config-2026-12-29.md`.

**For Localize API error messages, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to configure Stripe Terminal API error messages for cardholders or operators. Android and iOS require SDK 5.6.0 or later, and smart readers require software v2.43 or later. Android requires `LocaleConfig` at `Terminal.init()` from 6.0.0. Earlier supported Android versions and iOS allow omission, leaving messages in English (L9–13, L139, L170). Choose a fixed locale or the card’s preferred language with device-locale fallback. Only Tap to Pay on Android and smart reader contact transactions support card language extraction (L121–130, L266–275). Stripe seeks a same-language match for an SDK-accepted unlisted tag before using `en-US` (L77). Check `localizationResult` for backend localization. SDK and reader errors remain in English. Use error codes for logic and show cardholders only iOS `card_error` or Android `ApiErrorType.CARD_ERROR` messages (L15–23, L200–202, L236–238).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described unsupported locale requests as resolving to `en-US` (L77, L202, L238). December 29, 2026 clarifies that Stripe first looks for a supported locale in the same language when the SDK accepts a tag outside the table. If Stripe finds no match, `resolvedLocale` returns `en-US` (L77, L202, L238). Both captures retain the same supported locale table, fixed and card-preference strategies, and distinction between the SDK’s `requestedLocale` and Stripe’s `resolvedLocale` (November 7 and December 29, L79–128, L202, L238). The wording establishes a documentation clarification without dating a runtime change.

Approved in the independent source review.

## S3100 · Accept in-person payments for a direct retail business

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-get-started-use-cases-in-person-payments.md` → `raw/stripe-get-started-use-cases-in-person-payments-2026-12-29.md`.

**For Accept in-person payments for a direct retail business, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a direct retail POS, Stripe recommends an S700 or S710 and a backend authenticated to the Stripe API. The December 29, 2026 guide also lists standalone reader mode and the Terminal app on supported iPhone or Android devices as public-preview alternatives to building the integration (lines 9–24, 27–38). A simulated reader supports sandbox development. Hardware testing and live payments require a physical reader connected over Wi-Fi or docked Ethernet and registered at a location (lines 13, 50–67). Create a `PaymentIntent`, choose automatic or manual capture, send its ID to the reader’s `process_payment_intent` operation and check `terminal.reader.action_succeeded` or `terminal.reader.action_failed` for the authorization outcome. Manual capture requires a separate capture after authorization (lines 69–99). Physical test cards work only in sandbox with pre-certified readers and return an error in live mode. Activate the account, create a live-mode location and re-register the reader there before taking real payments (lines 107, 142–157).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide labeled the Terminal app on supported iPhone or Android devices private preview and named the Terminal SDK for creating and updating a `PaymentIntent`. On December 29, 2026, it labeled the app public preview and explicitly assigned those operations to the Stripe API on the backend, resolving the earlier mismatch with the server-driven setup (both captures, lines 11, 17 and 71). The coding-agent CLI installation guidance moved from npm to an operating-system script and a new terminal (both captures, line 36). Both guides recommend S700/S710, label standalone reader mode public preview and retain the same authorization, webhook, capture and live re-registration steps. Revised example IDs do not establish an API behavior change (both captures, lines 9–13, 73–99 and 154–157).

Approved in the independent source review.

## S4861 · Transfer funds

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-transfer.md` → `raw/stripe-treasury-transfer-2026-12-29.md`.

**For Transfer funds, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide covers moving your own funds. Use **Transfer** between financial accounts in the same or different currencies, use conversion within one account and use Global Payouts for third parties (L7–17, L49–53). To fund a payments balance, use the Dashboard or `/v1/topups` with `financial_account_source`. For US accounts, split transfers above 99,999,999 USD across requests and check the top-up object for status (L19–47). For your linked bank account, the minimum is 0.01 USD, GBP or EUR, one API minor unit. Local maxima are 1,000,000 in each sending currency and the USD wire maximum is 10,000,000 USD. Same-currency transfers are free and typically take 1–2 business days. The outbound example uses `2026-12-16.preview` (L55–111). Stablecoin transfers were in US public preview and private preview elsewhere in eligible countries. Conversion estimates can change. Verify wallet or exchange support for the selected asset and network before sending because unsupported deposits might be uncredited or unrecoverable (L113–124, L208–216). For recurring transfers from your payments balance, select the receiving financial account, save a daily, weekly or monthly schedule, then save all revenue or a percentage of each payout. Stripe sends the remainder to your external bank account. **On** indicates an enabled schedule. Changes take 1–2 business days to take effect (L218–236).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described a recurring target amount with the remainder going to an external account if linked. On December 29, 2026, it described a percentage of each payout with the remainder going to your external bank account. Both captures retained all-revenue transfers, daily, weekly or monthly schedules and 1–2 business days for changes to take effect (Nov L209–227, Dec L218–236). December explicitly distinguishes **Transfer** between owned financial accounts, including across currencies, from conversion within one account (Nov L7–16, L47–51, Dec L7–17, L49–53). November applied the same stablecoin asset table to Global Payouts. December retains the Treasury asset list, points to separate recipient-wallet guidance and warns that unsupported asset and network combinations for your own wallet may leave deposits uncredited or unrecoverable (Nov L132–146, L199–207, Dec L138–152, L204–216). The top-up example omits November’s `2026-10-28.endive` header and the outbound transfer example advances from `2026-10-28.preview` to `2026-12-16.preview`. The US top-up cap and external bank limits are unchanged. The examples establish no required API migration (Nov L30–47, L61–105, Dec L31–47, L67–111).

Approved in the independent source review.

## S4725 · Customization

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-payments-ready-made-apps-customization.md` → `raw/stripe-terminal-payments-ready-made-apps-customization-2026-12-29.md`.

**For Customization, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how to configure standalone readers and the Stripe Terminal app. Choose default or location-specific settings, edit **Ready-made apps**, then use **Apply changes** for defaults or **Apply customizations** followed by **Apply custom settings** for custom settings. Restart the reader or close and reopen the app. Shared fields cover both experiences at the same Location. API configuration requires preview access (L9–15, L40–45). Payment methods depend on amount, Location country and any required activation. Selecting **Card-present payments** and **Manual preferred** exposes optional authorization controls. With `manual_preferred`, supported methods require later capture through the Dashboard or API. Unsupported methods capture automatically. Increases require the API (L51–55, L66–85). Reader refund controls require transaction history, and an optional refund PIN must have five digits. Only Super Administrators, Administrators and Terminal Specialists can modify passcodes. Developers can view them but cannot modify them. In the app, the Terminal Operator role blocks refunds and Dashboard access (L126–143). Standalone reader tipping requires the same tipping option for all currencies. Save each currency’s values and then apply the settings to readers (L147–155).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers through **Manage locations**, **Add configuration** or **Edit configuration**, an experience filter, **Done** and **Apply changes**. It listed descriptor fields, optional reader passcodes and a separate tipping filter (L20–21, L40–46, L125–146). On December 29, 2026, Stripe documents separate default and custom confirmation paths, the **Card-present payments** and **Manual preferred** selections that reveal authorization controls, and a descriptor editor that starts with the effective configured static descriptor or falls back to the account statement descriptor (L40–45, L82–85, L93–99). It now explicitly requires transaction history for refund controls, specifies five digits for an optional reader PIN and instructs users to choose one tipping option across currencies, save each currency’s values and then apply settings (L140–155). Both captures retain automatic capture shortly after authorization by default, automatic fallback when manual capture is unsupported, API-only increases and role-based app refund restrictions. Both limit passcode modification to Super Administrators, Administrators and Terminal Specialists while allowing Developers to view passcodes (November 7 L66–77, L113–123, December 29 L66–78, L126–136).

Approved in the independent source review.

## S4722 · Use Terminal ready-made apps to accept in-person payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-payments-ready-made-apps.md` → `raw/stripe-terminal-payments-ready-made-apps-2026-12-29.md`.

**For Use Terminal ready-made apps to accept in-person payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to accept in-person payments without code. Register a production S700/S710 or V660p, assign a Location, enable standalone mode in the Dashboard and reboot. Developer kits and readers running an app on device are excluded. Alternatively, download the Stripe Terminal app on a Tap to Pay–compatible iPhone or Android device, sign in and select an account and location. Other readers require a custom Terminal SDK or Stripe API integration. Both options require internet access. Enter an amount and collect a supported payment. Stripe shows the processed payment in the Dashboard and makes it retrievable as a `PaymentIntent` (L9–50). Neither option supports surcharging or offline payments. Only standalone supports on-reader tipping and P2PE. Receipts confirm card payments only and do not satisfy fiscal documentation requirements (L54–75, L83).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, standalone mode was labeled public preview and the mobile app private preview. Mobile users were directed to request access by email (L13–14, L41). On December 29, 2026, both labels were absent and mobile users were directed to download the app from the App Store or Google Play (L13–14, L41). These edits do not establish rollout or eligibility. December added an explicit unsupported entry for surcharging on both options (November L52–74, December L52–75). Automatic test receipts remained limited to the tester’s own email or another sandbox user’s verified email. For other addresses, December expanded the Dashboard instructions to select the payment’s sandbox and open Payments (November L80, December L81). Supported devices, internet requirements, collection steps and refund controls were unchanged. The standalone refund example still passes the `PaymentIntent` ID as `payment_intent` despite a placeholder spelling change (November L16–35, L39–50, L86–100, December L16–35, L39–50, L87–101).

Approved in the independent source review.

## S4525 · Full-page apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-full-page-apps.md` → `raw/stripe-stripe-apps-patterns-full-page-apps-2026-12-29.md`.

**For Full-page apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

To build a full-page Stripe Dashboard view, the December 29, 2026 Full-page apps guide requires a new or existing app, `@stripe/ui-extension-sdk` version `9.2.1` or later, the latest Stripe Apps CLI plugin and a `stripe.dashboard.fullpage` viewport in `stripe-app.json`. It also directs developers to review and download the example app and review the routing guide (L13–20, L43–60). The general SDK minimum does not establish support for all the list features. Upgrade Stripe's UI extension SDK, December 29, 2026, documents the stable `ListPage` import from `@stripe/ui-extension-sdk/ui` and the addition of `search`, `filters`, `sort` and `rowConfig` in `9.5.0` (L34, L46–49). Wrap custom layouts in `FullPageView`. For a dedicated list, render `ListPage` at the root outside that wrapper, handle search, filtering, sorting and pagination in the app and configure row links for details. For a table inside a tab, use `DataTable` and route row clicks through `navigateToAppRoute` (Full-page apps L34, L168–179). A `DetailPage` must be the route root outside `FullPageView`. The separate detail route hides the tabs, so provide a breadcrumb back to the list (Full-page apps L212–239).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe instructed every full-page app to wrap its content in `FullPageView`, demonstrated that wrapper around customer details and used `DataTable` for the list example (Full-page apps L34, L69–80, L173–201). On December 29, 2026, Stripe specified `FullPageView` for custom layouts, introduced root-level `ListPage` guidance for dedicated lists with app-managed controls, retained `DataTable` for embedded tables and required `DetailPage` as the unwrapped route root (Full-page apps L34, L69–76, L168–179, L212). The examples changed `navigateToAppRoute` and `createAppRoute` from positional arguments to a single object with `key` and `params` without announcing a breaking change (November 7 L104, L190, L220, December 29 L100, L196, L226). Both captures retain the general SDK minimum of `9.2.1`, the latest CLI plugin, the full-page viewport, URL-driven tabs, overview charts and `FocusView` create and edit drawers (November 7 L13–20, L64–66, L124–168, L238–240, December 29 L13–20, L64–66, L120–164, L243–245). Separately, Upgrade Stripe's UI extension SDK, December 29, 2026, dates the stable `ListPage` import from `@stripe/ui-extension-sdk/ui` and the addition of `search`, `filters`, `sort` and `rowConfig` to `9.5.0` (L34, L46–49).

Approved in the independent source review.

## S2911 · Access Stripe data with the API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-api.md` → `raw/stripe-data-api-2026-12-29.md`.

**For Access Stripe data with the API, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how to browse schemas, submit SQL in `query.sql` to a `QueryRun` or supply a report name or ID and parameters to a `ReportRun`. Use a restricted key with `data_queries_read` or `data_reports_read` as appropriate and send `Stripe-Version` for v2. The schema example uses `2026-10-28.preview` (lines 40–78). Check `status` before waiting because an identical run may already have succeeded. Retrieve the returned ID for CSV or inline rows (lines 80–94). Per account or organization, live mode permits 10 query and 5 report creates per second and 100 and 50 running respectively. A sandbox permits one create per second and 10 running for each type. Queries exceeding 90 minutes fail. Files are capped at 5 GB. Both run types share 50 GB per UTC day and 100 GB per week starting Thursday at 00:00 UTC, separately for live mode and sandboxes. Successful runs count at file size after any ZIP compression. Retry rate-limit `429` responses with exponential backoff, but wait for the specified reset on result data `429` responses (lines 123–131).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the overview described a create response as `running` and advised exponential backoff for `429` responses (lines 34, 80, 123–130). On December 29, 2026, it tells readers to check for an already successful identical query or report run before waiting. It documents shared result allowances of 50 GB per UTC day and 100 GB per week per account or organization, separately for live mode and sandboxes, and says retries fail until reset when either allowance is reached (lines 34, 80, 127–131). For Stripe-defined reports, the MCP instructions now name `stripe_analytics` where November named `stripe_reports` (both dates, line 98). December adds `execution_failed` and `resource_limit_exceeded` to the webhook section’s query failure codes and warns that more may follow. November already named the latter for queries exceeding 90 minutes (both dates, lines 107 and 125). Both captures retain the same read permissions, v2 header requirement, CSV and inline retrieval options, creation rates, concurrency limits and 5 GB file cap (lines 48–70, 82–94 and 123–126 in each).

Approved in the independent source review.

## S2686 · Remediate missing tax information

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-identify-forms-missing-information.md` → `raw/stripe-connect-identify-forms-missing-information-2026-12-29.md`.

**For Remediate missing tax information, what is the concrete task and what limits, prerequisites or decision points affect it?**

Find Connect 1099 forms needing attention and check filing status before fixing payee information. Update unfiled forms directly. IRS acceptance means changes require a correction. Grouped TINs or state thresholds can bring apparently below-federal-threshold forms into scope (Remediate missing tax information, 2026-12-29 lines 9–38). Submit a correction only after both IRS and state acceptance, including `Accepted with errors`. For a state rejection, use the correction workflow so Stripe files a replacement. For a federal rejection, contact Stripe support (Correct tax forms, 2026-12-29 lines 24, 36–38, 82). Check the legal name, TIN type and digits. A hyphen alone does not cause an IRS mismatch, and a filing override does not fix one (Remediate missing tax information, 2026-12-29 lines 40–60). For unfiled forms, the Accounts API updates the account and reaches the form within 24–36 hours. CSV updates only the current year’s form. Both routes describe a transition to `Ready` once required information is supplied (lines 66–72). If using Stripe Onboarding, adding the 1099 capability pauses payouts for accounts above USD 600 in lifetime volume that lack the required name, address and verified TIN until Stripe has that information (lines 83–89). The private-preview W-9 request requires W-8 and W-9 collection, a missing or mismatched TIN, no open or completed W-8 or W-9 request, no full Stripe Dashboard access and a form covering one account. The platform must send the remediation link. The documented bulk route covers filed forms from tax year 2026 onward with federal status `Accepted with errors` and `irs_tin_name_mismatch` or `irs_tin_missing` (lines 92–108).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Remediate missing tax information described **Needs attention** by status and offered e-delivery and onboarding for assisted collection (lines 21–40, 77–91). On 2026-12-29, it explicitly included filed forms needing follow-up, including `Accepted with errors`, and distinguished direct updates to unfiled forms from the need for corrections after IRS acceptance (lines 19–38). Correct tax forms requires both IRS and state acceptance for correction submission, including `Accepted with errors`. Stripe files replacements for state rejections through the correction workflow. Federal rejections go to Stripe support (2026-12-29 lines 24, 36–38, 82). Remediate missing tax information added a private-preview W-9 request for eligible single-account 1099 forms with missing or mismatched TINs. Platforms collecting W-8 and W-9 forms must exclude accounts with full Stripe Dashboard access or open or completed W-8 or W-9 requests and send the individual remediation link themselves. The bulk instructions cover federal `Accepted with errors` filings from tax year 2026 onward with `irs_tin_name_mismatch` or `irs_tin_missing` (2026-12-29 lines 92–108). Both remediation captures retain the Accounts API’s 24–36-hour form update, current-year form-only CSV edits, Dashboard editing, e-delivery and onboarding (2026-11-07 lines 69–91, 2026-12-29 lines 66–89).

Approved in the independent source review.

## S3049 · Financial Connections use cases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-financial-connections-use-cases.md` → `raw/stripe-financial-connections-use-cases-2026-12-29.md`.

**For Financial Connections use cases, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose the collection flow for the intended use. Stripe’s 2026-12-29 guide recommends `SetupIntent`, `PaymentIntent` or Checkout for Canadian PAD in public preview and also lists Invoices for ACH. Verify the customer’s bank account before either debit. For Custom Connect payouts, use hosted onboarding or `SetupIntent` so the connected account can authenticate its own bank account. All three flows allow manual entry and microdeposit verification as a fallback, but accounts added through microdeposits provide no additional data (lines 13–21, 31–45, 47–61 and 63–80). For consented financial data, `Financial Connections Sessions` supports multiple accounts, some incompatible with ACH, without either fallback. Hosted agents use Link Agent Wallet for read-only access to permissioned data, and the company registers as a data recipient with financial institutions (lines 23–25 and 82–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide listed ACH, Connect payouts, financial products and hosted agents (lines 13–33). The 2026-12-29 guide adds Canadian PAD in public preview for payments from customers in Canada. It recommends `SetupIntent`, `PaymentIntent` or Checkout, requires verification before debit and describes manual entry and microdeposit verification as a fallback without additional account data for microdeposit-linked accounts (lines 13–21 and 47–61). Both captures retain the ACH and Custom Connect collection routes and fallback limits, the risk of ACH incompatibility with `Financial Connections Sessions`, and read-only hosted-agent access with company registration as a data recipient (2026-11-07 lines 15–33 and 37–108, 2026-12-29 lines 15–25, 27–45 and 63–114).

Approved in the independent source review.

## S3026 · Collect a bank account to use ACH Direct Debit payments with account data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-financial-connections-ach-direct-debit-payments.md` → `raw/stripe-financial-connections-ach-direct-debit-payments-2026-12-29.md`.

**For Collect a bank account to use ACH Direct Debit payments with account data, what is the concrete task and what limits, prerequisites or decision points affect it?**

Verify the customer’s bank account before an ACH Direct Debit. Hosted flows default to Financial Connections. Non-hosted integrations require additional steps such as Nacha mandate collection (December 29, 2026, lines 11–24 and 42). Stripe recommends `automatic` because some accounts cannot be verified instantly. Its manual fallback takes 1 to 2 business days for microdeposit verification. `microdeposits` allows only manual entry and microdeposits. Neither manual route provides balances, ownership or transactions. With `instant`, failed verification blocks payment or setup with that account. Offer another payment method when the `PaymentIntent` or `SetupIntent` status is `requires_payment_method` (lines 26–38). ACH debits require account and routing numbers. For optional data, activate Financial Connections, apply through the Dashboard and obtain approval. Non-Connect integrations using dynamic payment methods can configure permissions in the Dashboard or override them through the API. If passing `payment_method_types` directly, specify permissions on every call (lines 62–106). For retrieval, expand `payment_method` on the `PaymentIntent` and read `us_bank_account.financial_connections_account`, which is `null` after manual fallback (lines 114–138).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented `automatic` as the default with manual fallback, `instant` without fallback and `microdeposits` for manual verification only. Manual entry with microdeposits excluded additional account data (lines 24–32). December 29, 2026 retained those rules and explicitly recommended `automatic` because instant verification cannot cover every account. It added a 1 to 2 business day microdeposit verification time and explained that failed `instant` verification prevents payment or setup with that account. Offer another payment method when the `PaymentIntent` or `SetupIntent` status is `requires_payment_method` (lines 24–38). Data access approval, permission configuration and the null account ID after manual fallback remained unchanged (November 7, lines 56–100 and 108–132, December 29, lines 62–106 and 114–138).

Approved in the independent source review.

## S2604 · 1099-K form state requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-1099-k.md` → `raw/stripe-connect-1099-k-2026-12-29.md`.

**For 1099-K form state requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Connect’s December 29, 2026 state matrix to decide whether a 2026 Form 1099-K needs state filing, who submits it, when it is due and which state ID to supply. The IRS test requires both gross reportable payments above $20,000 and more than 200 transactions in a calendar year. State thresholds can differ and some requirements remained provisional (lines 9–13, 42–98). Stripe handles State Portal submissions and CFSF forwarding through the IRS. Direct filing can still be required in participating states. For withholding-only rows, you file directly if you withheld state taxes. Enter `state_tax_withheld` for eligible forms to be exported during Dashboard filing. Backup or state withholding may trigger additional reporting (lines 40, 102–111). Provide required IDs in Connect Tax form settings. Stripe recommends filing through the Dashboard by January 22, 2027. Payee delivery is due February 1 and IRS filing March 31 (lines 115–121).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed “Same as IRS” for Arkansas, Colorado, the District of Columbia, Indiana, Kansas, Kentucky, Louisiana, Maryland, Minnesota, North Dakota, Rhode Island, South Carolina, Utah, West Virginia and Wisconsin. December 29, 2026 lists January 31 for all 15. Maine and Mississippi went from unspecified dates to January 31 and February 28 respectively. Vermont’s threshold increased from $600 to $2,000 while its April 30 deadline stayed unchanged (both captures, lines 47–93). The December State Portal row links to pricing where November quoted USD 1.49 per form. This does not establish a price change (both, lines 17 and 107). Both captures retain the federal test of more than $20,000 and more than 200 transactions per calendar year, the same filing routes and fee conditions, and the January 22, 2027 Dashboard recommendation. Both warn that 2026 state requirements remain subject to change (November 7, lines 9–36, 96–117 and December 29, lines 9–36, 96–117).

Approved in the independent source review.

## S2925 · Configure Postgres for real-time syncing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure.md` → `raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-12-29.md`.

**For Configure Postgres for real-time syncing, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to connect a PostgreSQL database you own or manage to Stripe Data Pipeline. Use PostgreSQL 17 or later for Supabase and 13 or later elsewhere. Supabase and Neon offer Dashboard OAuth. Supabase also documents manual connection through **Postgres**. Supabase OAuth uses `stripe_sdp_data` by default and lets you change the suffix after `stripe_sdp_` (lines 7–27 and 92–112). For manual setup, use a dedicated user with `CONNECT` and `CREATE` and password authentication. IAM authentication and Lakebase’s one-hour OAuth passwords are unsupported (lines 35–50 and 114–124). Isolate each pipeline’s schema, allow all listed addresses and ranges for live sync, and use SSL. Stripe recommends hostname and certificate verification (lines 53–88). Select tables and create the pipeline. After confirming connectivity, Stripe backfills the tables and syncs changes on a near-real-time basis. Don’t modify or drop managed schemas or tables (lines 103–104 and 162–170).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide gave a general PostgreSQL 13 minimum and described Supabase OAuth with a choice of existing or new project (lines 19–24 and 89–95). On December 29, 2026, it specifies PostgreSQL 17 or later for Supabase and 13 or later for other providers. It now explains that Supabase OAuth needs no database password entry or pooler choice, that Stripe enables SSL enforcement and temporary access for an existing project, and that the default `stripe_sdp_data` schema has an editable suffix. It also describes manual Supabase connection through **Postgres** (lines 22–27 and 92–104). Both captures retain Neon OAuth, the `stripe` default schema for connection strings, backfill followed by near-real-time sync and the warning against modifying or dropping managed objects (November 7 lines 97–103 and 153–161, December 29 lines 106–112 and 162–170).

Approved in the independent source review.

## S4497 · Design your app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-design.md` → `raw/stripe-stripe-apps-design-2026-12-29.md`.

**For Design your app, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide directs developers to build a Dashboard UI extension. Choose a drawer for contextual actions, a full page for independent workflows, or both (L9–18). Use `ContextView` for each drawer view. The default drawer viewport covers pages without a page-specific view from your app. SDK access to the current details-page object requires permission. Use drawer views on list pages only for object-independent features and Home only for relevant overviews (L29–47, L92–94). Use `FullPageView` for custom full-page layouts. Render dedicated `ListPage` views and individual `DetailPage` routes as separate roots outside `FullPageView` (Design your app L111–115, December 29, 2026 Component hierarchy constraints L42 and Full-page apps L170). A `FocusView` opened from either placement blocks interaction with the rest of the page (L101–107). Styling is limited, with unrestricted color for the drawer indicator and manifest-based branding for the full-page header (L138–149).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described a drawer-based UI, required `ContextView` first per viewport and described launching `FocusView` from `ContextView` (L38–47, L92–112). On December 29, 2026, the guide distinguishes drawer, full-page and combined designs, documents a fallback drawer viewport and scopes the `ContextView` root instruction to drawer views. It adds full-page URL routing, `FullPageView` for custom layouts, an independently rooted `DetailPage` and opening `FocusView` from a full-page app (L9–29, L52–54, L92–115). The December 29, 2026 Component hierarchy constraints L42 and Full-page apps L170 clarify that dedicated `ListPage` views also stand outside `FullPageView`. Both captures require permission for SDK access to the current details-page object, reserve drawer views on list pages and Home for relevant use cases, and limit styling while allowing any drawer indicator color (November 7 L19–25, L51–65, December 29 L33–47, L138–144).

Approved in the independent source review.

## S4270 · Collect additional fraud data with Radar.js

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-sessions.md` → `raw/stripe-radar-radar-session-2026-12-29.md`.

**For Collect additional fraud data with Radar.js, what is the concrete task and what limits, prerequisites or decision points affect it?**

Collect missing browser and device signals for Radar when you tokenize cards yourself or through a third party, or send raw card numbers from your server. Skip sessions for payments using a preferred Stripe integration. For web payments, load Radar.js once with your publishable key or reuse Stripe.js on pages with payment UI. Never load both on one page. Native apps use iOS SDK v21.6.0 or later or Android SDK v16.9.0 or later (2026-12-29 lines 9–50, 155–167). Create the session late in checkout or when saving card details and send its ID to your server. The example generally advises continuing checkout on session errors (lines 52–78). For on-session payments, Stripe recommends attaching at PaymentMethod creation and PaymentIntent creation or confirmation. Creating a PaymentIntent with a session requires `confirm=true` and a charge attempt. For off-session payments, attach at PaymentMethod creation. Verify `radar_options.session` on the retrieved PaymentMethod or the PaymentIntent’s `latest_charge` (lines 84–130, 143–153).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe showed `stripe.createRadarSession()` for the web and said readers could verify attachment on the PaymentIntent or PaymentMethod (lines 22–48, 113–123). On 2026-12-29, Stripe recommends standalone `radar.createRadarSession()` for web collection without payment UI, allows Stripe.js reuse on pages with payment UI and says to load only one library per page. It explicitly tells clients to extract the session ID and send it to their server (lines 17–46, 58–78, 155–187). The December guide corrects the earlier PaymentIntent verification instruction. Retrieve the Charge identified by `latest_charge` because the PaymentIntent does not return `radar_options` (lines 143–153). Both captures retain direct PaymentMethod verification, iOS SDK v21.6.0 and Android SDK v16.9.0 minimums, recommended dual attachment for on-session payments, `confirm=true` for PaymentIntent creation with a session and PaymentMethod creation attachment for off-session payments (2026-11-07 lines 24, 54–100, 115–121 and 2026-12-29 lines 50, 84–130, 145–151).

Approved in the independent source review.

## S2605 · 1099-MISC form state requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-1099-misc.md` → `raw/stripe-connect-1099-misc-2026-12-29.md`.

**For 1099-MISC form state requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Connect’s December 29, 2026 US 1099-MISC matrix to check each state’s threshold, deadline, filing route and required ID. Some 2026 rules remained provisional. The general federal threshold is $2,000 or more, with $10 thresholds for royalties and payments in lieu of dividends or interest and $0.01 for fishing boat proceeds. Backup or state withholding may add obligations (lines 9–25). Stripe handles State Portal filings for an additional fee per form and CFSF filings, including direct-filing exceptions. For withholding-only rows, file with the state yourself if you withheld state tax. Enter `state_tax_withheld` so the Dashboard exports eligible forms when you file (lines 27–77, 85–94). Supply required IDs in Connect tax form settings. Delaware and Pennsylvania typically reject filings missing an issued ID. Stripe recommends Dashboard filing by January 22, 2027 for February 1 payee delivery. IRS filing is due March 31 (lines 98–104).

PASS · Q1 covers Stripe Connect 1099-MISC state filing for the 2026 tax season. Determine each jurisdiction’s threshold, deadline, filing responsibility and required ID. Preserve the federal box thresholds, provisional state requirements, withholding obligations, direct-filing fees, CFSF exceptions and Dashboard filing recommendation. The December 29 capture supports these instructions at lines 9–25, 27–81, 85–94 and 98–104. The quoted Pennsylvania and Mississippi rows and withholding instruction match lines 65, 51 and 92 respectively.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Between November 7 and December 29, 2026, Stripe’s 1099-MISC matrix moved 24 listed due dates from “Same as IRS” to January 31 and 11 thresholds from $600 to “Same as IRS”. Pennsylvania changed in both columns. Mississippi’s threshold fell from $601 to $600.01. Filing responsibility and requested IDs stayed the same (both captures, lines 25–77, especially 51 and 65). November 7 specified 1.49 USD per direct state filing. December 29 retained the fee but linked to pricing without quoting an amount, so the captures establish no price change (both, line 90). Both retained the federal thresholds, provisional state guidance and January 22, 2027 Dashboard recommendation for February 1 payee delivery ahead of the March 31 IRS filing deadline (November 7, lines 9–23 and 100, December 29, lines 9–23 and 98–100).

PASS · Q2 compares the November 7 and December 29, 2026 1099-MISC matrices. Exactly 24 due dates changed from “Same as IRS” to January 31, and 11 thresholds changed from $600 to “Same as IRS”. Mississippi changed from $601 to $600.01. Filing responsibility and requested IDs remained unchanged across both matrices at lines 25–77. Both captures retain the direct-filing fee, although December 29 replaces November’s 1.49 USD amount with a pricing link at line 90. Neither capture establishes a price change. Federal thresholds and provisional guidance remain unchanged at lines 9–23, as do the recommended Dashboard filing date and federal deadlines at November 7 line 100 and December 29 lines 98–100.

## S4780 · Treasury for agents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-agents.md` → `raw/stripe-treasury-agents-2026-12-29.md`.

**For Treasury for agents, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to connect an AI agent to Stripe’s MCP server to inspect balances, convert currency within a Treasury account, set up recipients, send Treasury funds to recipients or transfer funds between supported Stripe balances. All five tools are in public preview and require the permissions listed for each tool. By default, users must review and approve actions resulting in live money movement (L9, L187–L199). Choose OAuth for delegated user access or an agent API key for independent, persistent application access. OAuth permissions can differ by environment. Refreshing tokens cannot extend the session beyond 14 days from initial authorization, after which the user must reconnect and authorize again (L149–L158). The guide points to separate Treasury availability information (L9).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Codex instructions covered adding Stripe and naming the agent key environment variable. The guide described OAuth consent without giving a session lifetime and went from VS Code directly to other clients (L69–L87, L95–L118, L133–L140). On December 29, 2026, the guide explicitly directs Codex OAuth users to run `codex mcp login stripe` without an API key. Agent key users set `bearer_token_env_var` in `~/.codex/config.toml` and set the variable in their shell before starting Codex. They can skip the login command (L69–L93). The guide also adds Muse setup and documents OAuth refresh token expiry and a fixed 14-day session limit from initial authorization, followed by reconnection and reauthorization (L120–L128, L156–L158). Both captures list the same five public preview tools, permissions and default requirement to review and approve live money movement (November 7 L167–L181, December 29 L187–L199).

Approved in the independent source review.

## S4720 · Stripe Terminal global availability

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-global-availability.md` → `raw/stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-12-29.md`.

**For Stripe Terminal global availability, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a Stripe Terminal integration, check the Terminal location and Stripe account country against the payment method and reader matrix, review regional requirements and use local currency. The December 29, 2026 guide marks only Gibraltar as Tap to Pay only. Mexico remains in preview, and the country listing alone does not establish reader or account eligibility (L9–55, L59, L63–80). Hong Kong UnionPay is listed in public preview on WisePad 3, T600, S710 and both Tap to Pay platforms. Request private-preview access through Stripe Sales for the other markets identified in L88. WisePOS E requires inserted EMV chips for UnionPay and JCB, and mono-branded UnionPay cards cannot use offline mode (L69, L84, L88–90).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7 and December 29, 2026 guides list the same 24 main and 16 preview markets. November marked Gibraltar and Mexico as Tap to Pay only. December marks only Gibraltar and keeps Mexico in preview without specifying eligible Mexican hardware (both L9–55). Hong Kong UnionPay changed from private preview on iPhone and Android Tap to Pay to public preview on those platforms plus WisePad 3, T600 and S710 (both L69, L88). December adds Android Tap to Pay for JCB in Canada, Australia and New Zealand and lists Japan for WeChat Pay, both absent from those November entries (both L74, L76). Local currency, WisePOS E chip insertion for UnionPay and JCB, and the offline exclusion for mono-branded UnionPay cards remain unchanged (both L59, L84, L90).

Approved in the independent source review.

## S4860 · Store funds

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-store-funds.md` → `raw/stripe-treasury-store-funds-2026-12-29.md`.

**For Store funds, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide explains how to select a business’s financial account and add USD, EUR or GBP in Treasury. No further currency can be added once all available currencies are configured. The separate US bank account product holds only USD (L20–L22, L29–L51). Eligible businesses in supported countries can enable OUSD or USDC alongside fiat balances. Outside the US, stablecoin balances were in private preview. Only one financial account per Stripe account can hold a stablecoin balance, only one stablecoin storage currency is allowed, and enabling it prevents removal and account closure even at zero. Direct conversion requires support for both currencies (L12, L89–L95, L109–L115, L124). Currency removal requires multiple currencies and excludes stablecoins, bank account currencies and the primary currency while others remain. Zero the currency balance and update or cancel scheduled or recurring payments in it or they fail. For closure, leave one currency and transfer out all remaining funds. The only open financial account might be ineligible for closure (L53–L85).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers to Dashboard settings under **Settlement and transfer rules** to add currencies and linked out for direct stablecoin conversions (L37–L53, L61–L77). On December 29, 2026, the guide explicitly covers multiple financial accounts, directs readers to select an account in Treasury, and distinguishes the US-only USD bank account (L9–L22, L39–L51). It adds currency removal and closure steps, warns that unchanged scheduled or recurring payments in a removed currency fail, and says only one financial account per Stripe account can hold a stablecoin balance. Enabling it blocks removal and closure even at zero. Direct conversion requires the account to support both currencies and now has Dashboard steps (L53–L85, L93–L95, L109–L115). Both captures allow one of OUSD or USDC per financial account alongside multiple fiat balances, describe conversion of mismatched incoming stablecoins and conversion at fiat payout, and identify private preview outside the US (November L57–L75, L87, December L89–L105, L124).

Approved in the independent source review.

## S2846 · Manage W-8 and W-9 form requests

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-w8-w9-tax-forms-manage.md` → `raw/stripe-connect-w8-w9-tax-forms-manage-2026-12-29.md`.

**For Manage W-8 and W-9 form requests, what is the concrete task and what limits, prerequisites or decision points affect it?**

After enabling and configuring collection, use Stripe’s Tax forms Dashboard to review connected accounts’ W-8 and W-9 requests. A US account’s W-9 stays **Submitted** while IRS matching is pending or shows a mismatch. Stripe accepts it on a match and accepts W-8s and non-US accounts’ W-9s on submission (2026-12-29 lines 9–23). To withdraw open requests, select accounts on **All**, **Requested** or **Needs attention**. To cover the current tab’s filtered results, leave all accounts unselected, choose **Manage requests**, click **Withdraw forms**, then click it again to confirm. The limit is 10,000 accounts at a time. Withdrawal leaves submitted and accepted forms intact. CSV and single-account routes are also documented (lines 40–59). Only **Needs attention**, **Submitted** and **Accepted** forms qualify for individual PDF downloads by eligible team members or for export. Two-step authentication is required. In live mode Stripe asks for identity verification for individual downloads and may ask for exports. Protect PDFs containing full TINs and CSVs containing personal details (lines 61–85, 95).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe described withdrawing selected accounts or uploading a CSV. It listed eligible statuses for individual PDFs but left bulk export eligibility unspecified (lines 40–58, 64–74). On 2026-12-29, it added instructions to leave accounts unselected and confirm withdrawal across filtered results, documented a limit of 10,000 accounts at a time, and identified a withdrawal template, a single-account **Remove requirement** route and the **Current filters** job label (lines 40–59, 102). It clarified that only **Needs attention**, **Submitted** and **Accepted** forms can be exported and that **Export** is disabled when no selected account qualifies (line 76). Both captures say withdrawal immediately closes open requests without affecting submitted or accepted forms, and leaving accounts unselected for export covers the filtered current tab (2026-11-07 lines 47, 68–70 and 2026-12-29 lines 47, 78–80).

Approved in the independent source review.

## S2606 · 1099-NEC form state requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-1099-nec.md` → `raw/stripe-connect-1099-nec-2026-12-29.md`.

**For 1099-NEC form state requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

For the 2026 tax season, use Stripe’s December 29, 2026 Connect matrix to check each state’s 1099-NEC threshold, filer, due date and required ID. The IRS threshold is $2,000 or more in total reportable payments. Some state rules remain provisional, and backup or state withholding can add reporting obligations (lines 9–17, 19–73). Dashboard filing covers the IRS and qualifying states. State Portal filing carries an additional per-form fee. CFSF generally forwards IRS-filed forms without an additional fee, with direct filing by Stripe where required. You must file directly with a withholding-only state only if you withheld state taxes. Enter the amount in `state_tax_withheld` so Stripe automatically exports eligible forms with that field when you file in the Dashboard (lines 77–84). Supply required IDs in Connect tax form settings. Delaware and Pennsylvania typically reject filings missing an issued ID. Stripe recommends filing by January 22, 2027 in the Dashboard for the February 1 IRS filing and payee delivery deadline (lines 90–96).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Between November 7 and December 29, 2026, Stripe’s 1099-NEC matrix raised Arkansas from $600 to $2,500 and lowered Mississippi from $601 to $600.01. California, Delaware, Hawaii, Idaho, Maine, Massachusetts, Montana, Oregon and Pennsylvania changed from $600 to the unchanged IRS threshold of $2,000 or more in total reportable payments. Maine went from no listed due date to the IRS due date (both captures, lines 11, 22–23, 26, 30–31, 38, 40, 43, 45, 56–57). The December guide links to pricing instead of quoting November’s USD 1.49 State Portal fee per form. The additional fee still applies, but the captures do not establish a price change (both, line 82). Filing responsibilities, withholding exports, required IDs, the January 22, 2027 Dashboard recommendation and the February 1 IRS filing and payee delivery deadline stayed the same (November 7, lines 17–73, 77–96 and December 29, lines 17–73, 77–96).

Approved in the independent source review.

## S4280 · Testing Stripe Radar

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-testing.md` → `raw/stripe-radar-testing-2026-12-29.md`.

**For Testing Stripe Radar, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the sandbox Dashboard or create a charge with a test API key to distinguish rule-dependent `highest` risk, always-blocked `highest` risk and `elevated` risk. The `bot` and `card_testing` fixtures apply only to the `Payment Evaluation API`. For name verification, create a sandbox evaluation with `4000001240002006`, which uses Oscar Pops as the inferred name (2026-12-29, lines 9–49). Before adding or updating a rule, inspect historical live-mode matches and weigh fraud prevention against the cost to legitimate customers. An Allow backtest cannot reveal which blocked charges would have been fraudulent. For accounts in the reroute rules private preview, consider bank returns such as insufficient funds. Rerouting sends nothing to the bank, moves no funds and leaves a final charge that cannot be retried. The customer must pay another way (lines 71–93).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe documented `fraudulent_payment` card tests, SEPA and ACH sandbox blocks, historical live-mode backtesting and decisions for Block, Review, Request 3DS and Allow. **Blocked and failed payments** covered Radar or Stripe blocks and issuer declines (lines 9–49, 53–77). The 2026-12-29 guide retains that guidance and adds `Payment Evaluation API` tests for `highest` `bot` and `card_testing` signals and sandbox name verification (lines 9–67, 71–92). For accounts in the reroute rules private preview, the renamed **Blocked, rerouted, or failed payments** metric also counts Stripe reroutes and shows a **Rerouted by Radar** breakdown. The new Reroute row explains that the charge is final, no bank submission or funds movement occurs, and the customer must use another payment method (lines 77 and 93).

Approved in the independent source review.

## S4289 · Activity breakdown

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-activity-breakdown.md` → `raw/stripe-reports-activity-breakdown-2026-12-29.md`.

**For Activity breakdown, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide limits activity breakdown to platform account reports. To reconcile totals with individual transactions, click amounts in **Balance change from activity** on Balance summary or in **Payout reconciliation** or **Ending balance reconciliation** on Payout reconciliation. The breakdown inherits the report’s date range and currency (L9–28). Filter by customer, payment method type, country or product, then use **Download** for a CSV of all matching transactions across pages (L34–52). For an automatic payout’s `trace_id`, use the Payout reconciliation drilldown. The column is non-default and the ID depends on availability from the receiving bank or payment network (L84–109).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, none of the three Stripe activity breakdown tables listed `trace_id`, and the closing Balance summary notes mentioned payout sections beyond the **Balance change from activity** section named in the access instructions (L25–26, L58–134, L144–145). On December 29, 2026, only the Payout reconciliation drilldown listed the non-default `trace_id` for an associated automatic payout when supplied by the receiving bank or payment network. The closing Balance summary notes now identify the same **Balance change from activity** section as the access instructions (L25–26, L58–135, L145–146). Both captures retained the platform account restriction, inherited date range and currency, filters and export of all matching transactions across pages (both dates, L19–52).

Approved in the independent source review.

## S4267 · Risk factors recommendations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-optimize-risk-factors.md` → `raw/stripe-radar-optimize-risk-factors-2026-12-29.md`.

**For Risk factors recommendations, what is the concrete task and what limits, prerequisites or decision points affect it?**

Collect fraud signals with one browser library per page. On pages without payment UI, use `Radar.js` to create Radar Sessions and send the session ID only with payments that need one. Keep `Stripe.js` where already loaded for Elements or embedded Checkout and load it directly from `https://js.stripe.com/endive/stripe.js`. Local copies are unsupported (Risk factors recommendations, December 29, 2026, lines 61–73). Do not use Radar Sessions for payments using preferred Stripe integrations, which already send sufficient information. Collecting a session for registration or login does not establish a need to attach it to a payment (Collect additional fraud data with Radar.js, December 29, 2026, lines 17–19). Direct integrations typically supply risk data explicitly. If needed, add email, name and billing address to the `Customer` and IP address, user agent and checkout URL to the `PaymentIntent` (Risk factors recommendations, December 29, 2026, lines 15–38). Disclose device and behavior collection. Radar scans per charge, so retries can lead to multiple scans. Charge-free setup is unscanned by default. To scan `SetupIntents`, enable **Use Radar on payment methods saved for future use** in Radar settings (lines 75–83).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Risk factors recommendations on November 7, 2026 recommended `Stripe.js` on every page (lines 61–69). December 29, 2026 specifies one library per page. Use `Radar.js` for Radar Sessions on pages without payment UI and send the ID with payments that need a session. Keep `Stripe.js` where already loaded for Elements or embedded Checkout (lines 61–71). The companion guide explicitly excludes payments using preferred Stripe integrations, regardless of whether a page has payment UI (Collect additional fraud data with Radar.js, December 29, 2026, lines 17–19). Both risk factor captures require loading `Stripe.js` directly from `https://js.stripe.com/endive/stripe.js` and exclude local copies (November line 69, December line 73). The recommended integrations and estimated model improvements remain the same (both captures, lines 17–38), as do per-charge scanning and the opt-in for charge-free `SetupIntent` scans (November line 79, December line 83).

Approved in the independent source review.

## S3628 · Accept in-person payments without writing code

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-no-code-in-person.md` → `raw/stripe-no-code-in-person-2026-12-29.md`.

**For Accept in-person payments without writing code, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept in-person payments without code, operate in a supported country and use a compatible device. If you’re new to Stripe, set up and activate an account. The December 29, 2026 guide lists the dedicated Terminal app in public preview for supported iPhone and Android devices with Tap to Pay. Sign in, select the account and location, enter the amount and collect payment with Tap to Pay (lines 11–19, 22–27, 49–51). Dashboard requires location permissions, NFC and a supported Android device or an iPhone XS or later with a passcode and iCloud sign-in. Its confirmation page signals success, and manual card entry is an option if Tap to Pay cannot be used (lines 27–29, 33–47). Public-preview standalone mode requires a compatible reader, such as the Stripe Reader S700/S710 or Verifone V660p. Enable the mode and reboot the reader before collecting payments (lines 11, 27–31, 53–61). Online charge minimums and maximums apply and vary by currency and payment method. The guide states that Strong Customer Authentication is required for customer-initiated electronic payments within the European Economic Area (lines 60, 75–81).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described the Terminal app as a private preview and directed readers to request access by email. The comparison table covered Dashboard and standalone mode (lines 11–15, 24–41). On December 29, 2026, the guide labels the Terminal app public preview, compares its requirements and payment methods, and directs readers to download it, sign in, choose the account and location, enter an amount and collect payment with Tap to Pay (lines 11–13, 22–27, 49–51). Both captures require operating in a supported country and describe Tap to Pay on iPhone and Android for the Terminal app, the same Dashboard payment and manual-entry steps, public-preview standalone mode on compatible Terminal readers, and the same charge limits and EEA authentication guidance (November 7, lines 11–21, 34–45, 47–71, 85–91 and December 29, lines 11–19, 27–31, 33–47, 53–61, 75–81). The revised preview label does not establish access for any particular account.

Approved in the independent source review.

## S4257 · Customer risk

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-customer-risk.md` → `raw/stripe-radar-customer-risk-2026-12-29.md`.

**For Customer risk, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Radar to assess a Stripe `Customer` by Customer ID and decide whether to block or review a payment. The December 29, 2026 guide requires an eligible Radar Pro account and permission to manage Radar rules to join through Radar Overview. Joining enables no controls (L11–20, L24–32). Test the default-off `highest` blocking control against past payments and review false positives before enabling it. Backtest custom `customer_risk_level` rules, which support `normal`, `elevated` and `highest` and act only during payment evaluation. Block `highest` matches only if policy and results support it. For `elevated`, review manually or use additional criteria. `unknown` means Radar could not determine risk (L36–38, L48–73). Asynchronous webhook delivery requires separate approval and a thin event destination in Workbench. Verify signatures and use `related_object.id` from the unversioned event to retrieve the assessment and any indicators with `Stripe-Version` set to `2026-10-14.preview` or a later preview (L94–114, L131–167).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described requesting private-preview access by email and using `customer_abuse_risk_level` in payment rules (L11–25, L47–58). December 29, 2026 describes joining in the Dashboard with an eligible Radar Pro account and rule-management permission, viewing risk indicators and separately enabling a default-off control that blocks `highest` payments. Custom rules now document `customer_risk_level` (L11–20, L40–73). Both guides require a Customer ID, retain the same three rule values and backtesting advice, and use `customer_abuse_risk_level` in Sigma with 90-day metrics (November L35–75, December L30–38, L64–90). Both describe asynchronous risk changes and thin notifications with empty `data`. November showed `2026-10-28.preview` for signal retrieval (L79–131). December explicitly requires separate webhook approval and Workbench setup, identifies the notification as unversioned and specifies `2026-10-14.preview` or a later preview for retrieval. Its `2026-12-16.preview` example shows optional indicators on the signal, outside the event (L94–114, L131–167).

Approved in the independent source review.

## S2633 · Correct tax forms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-correct-tax-forms.md` → `raw/stripe-connect-correct-tax-forms-2026-12-29.md`.

**For Correct tax forms, what is the concrete task and what limits, prerequisites or decision points affect it?**

A Stripe Connect platform can correct a filed 1099 accepted by the IRS and state. For `Accepted with errors`, review the warning, contact support if directed, verify a mismatched name and TIN with the payee, then correct through the editor or CSV, review and file. Stripe files replacements after state rejection. Contact Stripe support for federal rejection. You cannot change form type or combine a payee name or TIN correction with totals on one form. Quick Correct copies all differing identity values for platform admins. Update the account first for permanent changes. **Ready** applies regardless of threshold and filing requires a separate **File** action (December 29, 2026, lines 36–38, 49–82, 84–105, 109–117).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe required IRS and state acceptance but did not specify how to handle `Accepted with errors` (lines 15–21, 66–68). On December 29, 2026, Stripe explicitly included those forms and directed platforms to review the warning, verify mismatched names and TINs with payees, contact support when directed, then use the editor or CSV, review and file. For tax year 2026 onward, platforms can review `federal_filing_error` in bulk CSV exports (lines 69–82). Both captures distinguish state replacements from federal rejection requiring support and keep **Ready** independent of threshold with a separate filing action (November 7 lines 33–35, 100–104 and December 29 lines 36–38, 113–117).

Approved in the independent source review.

## S4778 · Treasury

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury.md` → `raw/stripe-treasury-2026-12-29.md`.

**For Treasury, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide covers managing a business’s own settled earnings and funds. Platforms serving connected accounts have a separate guide (L9–L15). Eligible businesses can open another account of the same or a different type in Dashboard Treasury through **Add account or currency**. Adding funds and managing settings require administrator access (L44–L48, L137). The guide lists the US and UK and identifies Australia and 21 European countries as private previews with email access requests (L52–L110). US-only DDA bank accounts hold USD only. The business is the direct holder, while Stripe tracks each business’s share in an FBO business account. Check Dashboard agreements and disclosures for ownership and access terms (L22–L40, L82). Only one financial account per Stripe account can have a stablecoin balance. Eligible accounts can hold OUSD or USDC under US public preview or private preview in other eligible countries. Adding a stablecoin permanently prevents its removal and account closure, even at zero balance (L114–L116). US DDA deposits may qualify for ordinary FDIC insurance. FBO USD may qualify for pass-through coverage where FDIC rules permit, excluding primary accounts, v1 `Balance` accounts with null `type`, v2 `FinancialAccount` accounts with `type` set to `payments` and accounts marked ineligible in the Dashboard. Coverage is up to 250,000 USD per depositor per financial institution in the same ownership category and protects only against failure of an FDIC-insured depository institution. Stripe is not a bank or an FDIC-insured depository institution. Fifth Third Bank exclusively provides bank accounts and holds funds eligible for pass-through coverage (L118–L139).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe called the US DDA a checking account and listed Treasury in public preview in the US and UK (L20–L28, L42–L59). On December 29, 2026, the guide calls it a bank account and explicitly limits it to USD. It omits the US and UK public-preview labels without confirming general availability and adds private-preview requests for businesses in 21 listed European countries (L24–L30, L52–L57, L70–L110). December adds a monthly statements link and instructions for opening multiple accounts, including accounts of the same type. It also specifies one financial account with a stablecoin balance per Stripe account and warns that adding a stablecoin prevents removal and account closure even at zero balance (December L17, L42–L48, L116, compared with November L13–L18, L38–L42, L63–L67). Both captures retain the US-only DDA structure, Australian private preview, OUSD and USDC eligibility with US public preview and private preview elsewhere in eligible markets, the distinction between ordinary DDA and conditional FBO pass-through FDIC coverage, and administrator access for adding funds and managing settings (November L20–L38, L46–L86, December L22–L40, L56–L60, L82, L114–L137).

Approved in the independent source review.

## S2902 · How Data Pipeline works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-access-data-in-warehouse.md` → `raw/stripe-data-access-data-in-warehouse-2026-12-29.md`.

**For How Data Pipeline works, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Data Pipeline to sync API-resource data for application queries or combine reporting data with business records. Choose the sync model based on datasets, schema and timing. Stripe excludes customers, businesses and users in India. The December 29, 2026 overview names Postgres but gives delivery terms only for warehouses and cloud storage. Accept the warehouse share to access core data within 12 hours, or provide cloud storage you own for Parquet files. Both routes describe full loads every 3 hours after the initial load, subject to table-specific schedules and regional dataset limits (lines 9–36, 98). Creating a pipeline through Organizations requires an organization-level Super Administrator, Administrator or Data Engineer role. Removing an account from the organization immediately stops its share (lines 49–58). For sandbox data, use `STRIPE_TESTMODE` and filter by the sandbox merchant ID (lines 100–104).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described general exports and directed sandbox users to `TESTMODE`, while its schema table listed `STRIPE_TESTMODE` (lines 9, 44–45, 104). On December 29, 2026, Stripe explicitly named Postgres and application queries, tied datasets, schema and timing to the sync model, and resolved the sandbox discrepancy by directing users to `STRIPE_TESTMODE` (lines 9, 44–45, 104). Both captures retain the sandbox merchant ID filter, the India exclusion, core warehouse access within 12 hours of share acceptance and full loads every 3 hours after the initial warehouse or cloud storage load, with some tables on different schedules (November 7 and December 29, lines 18–36, 98, 104). Neither destination section specifies Postgres delivery timing.

Approved in the independent source review.

## S4858 · Stablecoins in Treasury

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-stablecoins.md` → `raw/stripe-treasury-stablecoins-2026-12-29.md`.

**For Stablecoins in Treasury, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide directs eligible businesses to open Treasury in the Dashboard and add OUSD or USDC to a financial account. US balances were in public preview. Businesses in the listed private-preview countries could request access by email (L18–L126, L130, L179–L185). Choose the account carefully. Only one financial account per Stripe account can hold a stablecoin balance, and adding a stablecoin prevents its removal and account closure even at zero balance (L132). External fiat must pass through a supported Stripe fiat balance, and conversion requires both balances in the same account (L140–L147, L170). Check bank and wallet destination countries separately. Support varies by country, stablecoin and network. Both wallet directions list OUSD, USDC and USDC.e, although the diagram description mentions only USDC and USDC.e (L13–L16, L139–L142, L149–L158, L164–L172).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed businesses to Dashboard Balances and named USDC and USDC.e for external wallet transfers (L128–L157). On December 29, 2026, the guide directs businesses to Treasury and explicitly limits stablecoin balances to one financial account per Stripe account. Adding a stablecoin prevents removing it or closing that financial account even at zero balance (L128–L132). The December lists and diagram add OUSD for inbound and outbound wallets, while the accompanying prose retains the November pair (L139–L142, L149–L158). Bank payout references now point to Global Payouts. Wallet country references still point to Treasury transfers (November 7 L15–L16, L141, L169–L170, December 29 L15–L16, L143, L171–L172). Both captures describe US public preview, the same other private-preview business countries, the Stripe fiat balance step for external fiat and the same-account conversion requirement (November 7 L18–L126, L145, L168, December 29 L18–L126, L147, L170). The captures establish documentation changes without dating a rollout.

Approved in the independent source review.

## S2784 · Split tax forms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-split-tax-forms.md` → `raw/stripe-connect-split-tax-forms-2026-12-29.md`.

**For Split tax forms, what is the concrete task and what limits, prerequisites or decision points affect it?**

A platform can split a connected account’s 1099 between successive payees beginning January 4 of the following year, January 4, 2027 for a 2026 form. A TIN change alone may warrant an update or correction instead. Undo manual numerical edits first. An `Accepted with errors` filing status blocks splitting despite IRS acceptance. Review the warning, follow the correction workflow and contact Stripe support if a split is also needed (December 29, 2026, lines 9–25). Enter the legal entity change date to start the second payee’s period. You can update draft split totals before filing if needed. If the original was filed, use a correction to change split totals. Assign distinct, correct payee identities, then click **File** when `Ready`. Split forms support postal delivery only (lines 23–40). A platform payer change requires separate allocation. For connected accounts without full Dashboard access, start with unfiled first-period forms. Complete filing under the original payer before switching payer details and creating standalone second-period forms under the new payer (lines 44–61).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 explained how to undo numerical edits before splitting but gave no instructions for `Accepted with errors` (lines 21–27). December 29, 2026 explicitly says that status prevents splitting despite IRS acceptance. Review the warning, follow the correction workflow and contact Stripe support if a split is also needed (lines 21–27). Both captures retain the January 4 opening date in the following year, the manual-edit restriction, the split date as the second payee’s first day, separate filing after identity updates, postal-only delivery and the platform payer procedure starting with unfiled first-period forms (November 7 and December 29, 2026, lines 21–23 and 29–61 in each). The captures establish when the warning appeared in the documentation, without establishing when the restriction took effect.

Approved in the independent source review.

## S4855 · Direct debits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-direct-debits.md` → `raw/stripe-treasury-direct-debits-2026-12-29.md`.

**For Direct debits, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide directs the account holder to select a Treasury financial account and share its bank details with the business initiating a one-time or recurring debit. Stripe emails the holder at settlement (L7–L15). US ACH was in public preview and enabled by default for USD financial accounts. Disabling it on the selected account causes upcoming debits to fail, including those from saved vendors (L17–L32). The default is 50,000 USD per debit. Both default and overriding vendor limits can reach 500,000 USD. Stripe blocks excess amounts. Approving only listed vendors blocks all others regardless of amount, so add expected vendors first (L34–L53, L61–L73). UK Bacs was in private preview. Cancelling an arrangement prevents further debits by that party on that account (L99–L103). For unrecognized ACH debits, use the Dashboard within one business day of settlement. Contact treasury-support@stripe.com for later ACH disputes or unrecognized Bacs debits (L87–L97, L105–L107).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described the UK Bacs Dashboard view and cancellation in terms of “your financial account” (L101–L103). On December 29, 2026, Stripe described viewing arrangements across “your financial accounts” and cancelling further debits by that party on “that financial account” (L101–L103). The revised wording clarifies which account cancellation affects without establishing a change in availability. Both captures retained US ACH public preview and UK Bacs private preview, the 50,000 USD ACH default per debit, the 500,000 USD ceiling for default and vendor-specific limits, vendor restrictions and the one-business-day ACH Dashboard dispute window from settlement (November 7 and December 29, L9, L30–L36, L48–L53, L63–L73, L89–L97).

Approved in the independent source review.

## S4717 · How Terminal works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-how-it-works.md` → `raw/stripe-terminal-overview-2026-12-29.md`.

**For How Terminal works, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide helps businesses choose how to start in-person payments and manage readers. A typical setup includes a Stripe account, a fixed payment location or corporate address for mobile operations, a supported reader or Tap to Pay device and Dashboard tools. Register readers to locations for regional settings. Payment method support depends on country, reader and integration type (L15–23, L31–35). Standalone reader mode and the Stripe Terminal app on supported iPhone or Android devices were listed in public preview. Other paths include custom SDK or API integrations, Tap to Pay on compatible phones and supported partner integrations. Connect platforms can use readers for each connected account (L41–47). Encryption is on by default, with P2PE available to some businesses according to the guide (L37, L51).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 overview listed the Stripe Terminal app on supported iPhone or Android devices in private preview. The December 29, 2026 overview listed it in public preview. Standalone reader mode remained in public preview (both L41–43). Setup choices and payment method dependencies were unchanged (both L15–23, L31–35, L44–47). November 7 explained default E2EE, optional paid P2PE and implementation guidance inline (L51–57). December 29 directs readers to the Encryption guide for comparison (L51, L58). Both describe default encryption and P2PE for some businesses (L37). The captures establish a change in documentation, without confirming account access or a change in encryption terms.

Approved in the independent source review.

## S4523 · Empty state for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-empty-state.md` → `raw/stripe-stripe-apps-patterns-empty-state-2026-12-29.md`.

**For Empty state for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide explains how to show why data is missing and what users can do next. Its general prerequisites are a new or existing app and `@stripe/ui-extension-sdk` version `9.2.0` or later. Use onboarding if the whole app requires setup (L11–24). The full-page example imports `ListPage` from `@stripe/ui-extension-sdk/ui` (L36–40). Stripe’s December 29, 2026 guide *Upgrade Stripe's UI extension SDK* identifies `9.5.0` as the version that introduced that stable import and added `search`, `filters`, `sort` and `rowConfig` (L34, L46–49). Set `states.empty` on a full-page `ListPage` or `emptyMessage` on a `DataTable` within a larger layout. Both require no items and no active loading. Offer first-record creation only when appropriate. If search or filters hide records, offer to clear them. For filtered tables, use a plain message and a **Clear filters** link in the filter bar (L36–117). Use a compact `Box` for one empty section. Handle loading first, then fetch errors with retry, then successful empty results, then content (L119–171).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described `DataTable` empty messages and individual empty sections without separate full-page list instructions (L36–118). On December 29, 2026, Stripe added `ListPage` guidance for full-page lists. Set `states.empty` to a message or an object with a message and action. The list must have no items and have finished loading. Offer to clear unsuccessful searches or filters. The guide now places `DataTable` within a larger layout (L36–63). Both captures specify `@stripe/ui-extension-sdk` version `9.2.0` or later as a general prerequisite and retain the table creation versus filter-reset guidance, compact section layout and loading, error, empty, content order (November 7, L11–17, L66–146 and December 29, L11–17, L91–171). Stripe’s December 29, 2026 guide *Upgrade Stripe's UI extension SDK* dates the move of `ListPage` from `@stripe/ui-extension-sdk/ui/experimental` to `@stripe/ui-extension-sdk/ui` and the addition of `search`, `filters`, `sort` and `rowConfig` to `9.5.0` (L34, L46–49).

Approved in the independent source review.

## S4741 · Set up Verifone readers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-setup-verifone.md` → `raw/stripe-terminal-payments-setup-reader-verifone-2026-12-29.md`.

**For Set up Verifone readers, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a Stripe Terminal SDK or Stripe API integration, check the country and model, contact Sales to order or join a preview, then follow the V660p, UX700, P630 or M425 setup link (December 29, 2026, L7–22). The guide listed US general availability for P630 and UX700 and US and Canadian public preview for V660p and M425. It also listed V660p, P630 and UX700 in public preview in Belgium, Canada, Italy, the Netherlands, New Zealand, Norway, Poland, Spain and Sweden, and private preview in Ireland, the UK, France and Australia. Singapore’s private preview covered only V660p and P630 (L11). The November 7 V660p setup guide listed US general availability (L11), leaving US V660p status unresolved. Only V660p listed a battery, rated for 12 hours of active use. For Ethernet, V660p used an optional dock, P630 and M425 used a dongle, and UX700 listed no accessory (December L26–30, L37).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 capture ended with October 28 reader software `2.46.4.0` as its newest entry, listing general fixes and improvements (L44–48). The December 29, 2026 capture added November 16 version `2.47.4.0` with magstripe passthrough support. Long payment amounts shrink to fit, the progress bar more accurately shows the transition from `Verifying updates` to `Applying updates`, and a fix addresses a splash-screen loading error that could crash the Reader app (L43–51). The country and preview listings, requirement to contact Sales, model setup links and hardware specifications stayed the same (November L11–42, December L11–41). The V660p battery row moved onto one line and still specified three hours to charge, 72 hours on standby and 12 hours of active use (November L30–31, December L30).

Approved in the independent source review.

## S2915 · Search data resources

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-api-search.md` → `raw/stripe-data-api-search-2026-12-29.md`.

**For Search data resources, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s `Data Search API` preview to find relevant tables, metrics or reports without executing a query. Send `query` to `POST /v2/data/operations/search` with an API key and `Stripe-Version` of `2026-10-14.preview` or a later preview. Search requires no specific key permission. Results depend on account access, and metrics require `Metrics API` preview access. Omit `catalogs` to search all three or narrow the selection. Search returns a single page with a maximum set by `limit`, which defaults to 5 and accepts 1–20. Compare scores within that response only. Empty results can reflect restricted access. To run a result, construct the follow-up request and obtain `data_queries_read` for SQL query runs, `data_metrics_read` for metrics or `data_reports_read` for reports (December 29, 2026, lines 9–13, 25–49, 97–105, 115).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers to the `Analytics API` preview for metrics and to MCP’s `stripe_discovery` for search, with `stripe_analytics` and `stripe_reports` for execution (lines 27, 95–105). On December 29, 2026, the guide points to the `Metrics API` preview and uses the `stripe_data_search` intent of `stripe_analytics` for MCP search, followed by the same tool for execution (lines 27, 101–111). The SQL guide link changed from `/data/api/query-runs.md` to `/data/api/queries.md`. The example now uses `2026-10-28.preview`, but both captures specify `2026-10-14.preview` or a later preview. Both retain account-scoped discovery without a specific search permission, a single page with a maximum set by `limit`, which defaults to 5 and accepts 1–20, and separate execution permissions. Both warn that access restrictions can leave results empty (November 7, lines 25–38, 95–109 and December 29, lines 25–38, 101–115).

Approved in the independent source review.

## S4269 · Payment delinquency exposure

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-payment-delinquency-exposure.md` → `raw/stripe-radar-payment-delinquency-exposure-2026-12-29.md`.

**For Payment delinquency exposure, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Account Signals API to retrieve the estimated amount at risk from disputes and refunds if a connected account becomes delinquent. The December 29, 2026 guide invites email requests for early access (lines 7–25). For the latest estimate, filter the connected account’s signals by `type=["payment_delinquency_exposure"]`. By default only the latest signal per requested type is returned. For a ready notification, verify the webhook signature before processing and retrieve the signal using `related_object.id` because `data` is always `{}`. Both API examples use `2026-12-16.preview` (lines 97–107, 136–146). Read `payment_delinquency_exposure.exposure_amount.value` in the currency’s minor unit. Stripe multiplies trailing volume weighted by the business’s historical dispute timing by loss given default, which ranges from 0% to 100% (lines 58–95). Sandbox tests allow one high or low suffix at a time on the connected account’s `business_profile.name` and return an amount rather than a label (lines 181–202).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 the guide linked to `api-version=2026-07-29.preview` and told readers to listen for `v2.signals.account_signal.payment_delinquency_exposure_ready` (lines 23–25, 55–57). On December 29, 2026 the Account Signals reference links use `api-version=preview`, while retrieval and list examples show `2026-12-16.preview`. The guide now explains minor units, signature verification, retrieval using `related_object.id` from the thin event with empty `data`, the latest-per-type listing default and sandbox-only testing with one active suffix per account (lines 23–67, 97–107, 136–146, 181–202). These additions document how to use the signal without establishing a required version migration. Both captures describe email requests for early access, the same conditional loss calculation and follow-up Radar actions (November 7 lines 7–21, 27–53, 59–61 and December 29 lines 7–21, 69–95, 204–206). The earlier November wiki overview attributed the potential loss to the platform, but neither capture identifies who bears it (lines 7–9 in both).

Approved in the independent source review.

## S4524 · Filter controls

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-filter-controls.md` → `raw/stripe-stripe-apps-patterns-filter-controls-2026-12-29.md`.

**For Filter controls, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide directs developers to use the built-in `ListPage` filter menu for full-page lists and a `Chip` bar above a `DataTable` within another layout. Start with a new or existing app, install the latest Stripe Apps CLI plugin and review the UI components (L7–19, L24, L89–91). Use one chip per attribute. Only the suggested chip should open a `Menu` through a `Link`. Wrapping an active chip in a `Link` clears the filter and reopens the menu when the user closes it (L24–33). `Menu` accepts only `MenuItem` and `MenuGroup` children, so use dedicated fields for date ranges or checkbox-based multi-select (L153–157). Show **Clear filters** only when a filter is active and filter the data before passing `items` to `DataTable` for accurate pagination and row counts (L91–93).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described using `Chip` to filter `DataTable` rows without distinguishing full-page lists (L7–9, L17–22). On December 29, 2026, Stripe explicitly directed readers to the built-in `ListPage` filter menu for full-page lists and a `Chip` bar for tables within other layouts (L7–9, L17–19). Both captures give the same setup steps, separate suggested and active chip render paths, conditional **Clear filters** link, filtering before passing `items` and `Menu` child restrictions (November 7 L11–15, L24–29, L85–89, L149–153 and December 29 L11–15, L28–33, L89–93, L153–157).

Approved in the independent source review.

## S4724 · Use standalone mode with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-payments-ready-made-apps-connect.md` → `raw/stripe-terminal-payments-ready-made-apps-connect-2026-12-29.md`.

**For Use standalone mode with Connect, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs Connect platforms to enable standalone mode through a Configuration applied to the reader’s Location. The Stripe Terminal app doesn’t support Connect (L11–20). Register the reader to the connected account for direct charges. With a platform-registered reader, configure a destination account and enable `use_as_transfer_destination` for automatic transfer after capture, or create separate transfers after capture. The optional merchant-of-record setting uses the same connected account as the transfer destination in the Dashboard (L26–32, L42–47, L51–56, L61). If the platform pays Stripe fees, check Platform pricing tool eligibility by charge type, pricing model and payment method. For direct charges where the platform doesn’t pay Stripe fees, contact sales about revenue share eligibility (L67–68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide described standalone reader support and directed platforms through **Manage locations** > **Add configuration** or **Edit configuration**, then the **Standalone mode** filter, **Done** and **Apply changes** (L9–18, L47–55). On December 29, 2026, it explicitly excluded the Stripe Terminal app and documented platform controls under **Ready-made apps** > **Ready-made payments**. Enter one connected account ID under **Connect payment routing** for both **Merchant of record** and **Transfer merchant**. Default settings use **Apply changes**. Location-specific custom settings use **Apply customizations**, then **Apply custom settings** (L13, L49–57). Both captures retain connected-account registration for direct charges, platform registration for automatic destination transfers or separate transfers after capture, and the same fee options based on who pays Stripe fees (November 7 L24–45, L59–66 and December 29 L26–47, L61–68).

Approved in the independent source review.

## S2924 · Resolve common errors with real-time sync to Postgres

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors.md` → `raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-12-29.md`.

**For Resolve common errors with real-time sync to Postgres, what is the concrete task and what limits, prerequisites or decision points affect it?**

To connect Supabase to Stripe Data Pipeline, open **Connect** and the **Direct** tab, select the recommended **Session pooler** on port `5432` and set **Type** to **URI**. Direct connections require the Supabase IPv4 add-on. Use the dedicated Stripe user's credentials, retain the project-reference suffix and keep the connection string secure within the Stripe Dashboard (December 29, 2026, lines 15–37). After setup, check Stripe’s write access for **Sync error** and table selection, recent object changes and external writes for stale **Active** data. Backfill duration depends on data volume and database capacity. Keep the database reachable and managed schemas and tables unchanged, then run sync error checks if backfill stalls or enters **Sync error**. Omit credentials and private keys from support requests (lines 43–74).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Supabase setup used the **Connection string** section, with **URI** selected before **Session pooler** and port `5432` shown in the example (lines 23–28). On December 29, 2026, the guide uses the **Direct** tab, recommends Session pooler on `5432` before setting **Type** to **URI**, and explains that Transaction pooler on `6543` assigns connections per transaction and Direct connection defaults to IPv6 (lines 23–30). Both captures require the IPv4 add-on for direct connections and give the same dedicated-user, credential security and pipeline troubleshooting instructions (November 7, lines 23–72 and December 29, lines 25–74).

Approved in the independent source review.

## S4764 · Terminal SDK versioning and support

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-references-sdk-versioning.md` → `raw/stripe-terminal-references-sdk-versioning-2026-12-29.md`.

**For Terminal SDK versioning and support, what is the concrete task and what limits, prerequisites or decision points affect it?**

Check the Stripe Terminal mobile SDK version and upgrade to a supported release before end of life to preserve reader connections and payment processing. Native iOS and Android 1.x–3.x reach end of life in January 2027. The minimum native version becomes `4.0.0`, then rises to `5.0.0`, `6.0.0` and `7.0.0` after October 2027, 2028 and 2029 respectively (December 29, 2026 L35–L39, L74–L75, L81–L88). React Native betas follow their bundled native SDK deadlines and receive no fixes or security patches. `0.0.1-beta.23` and earlier lose connectivity and payment processing after January 2027. `0.0.1-beta.24` escapes that cutoff, but Stripe directs users to upgrade to `6.0.0` or later before January 2027 for features and fixes. Tap to Pay may require earlier upgrades (L58–L79, L102).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe advised React Native public preview users to use the latest SDK and said enforcement dates would follow at general availability (L77). On December 29, 2026, Stripe documented the standard native lifecycle for React Native `6.0.0` and later. Earlier betas receive no fixes, including security patches, and expire with their bundled native SDKs. Apps through `0.0.1-beta.23` lose reader connections and payment processing after January 2027. Stripe identifies `0.0.1-beta.24` as the first unaffected beta and directs users to `6.0.0` or later before January 2027 for features and fixes (L43, L56–L79). Both captures retain the native January 2027 cutoff for 1.x–3.x, the `4.0.0` reader minimum afterward, subsequent October 2027–2029 deadlines and the possibility of earlier Tap to Pay upgrades (November 7 L43–L61, L75, December 29 L45–L54, L81–L88, L102).

Approved in the independent source review.

## S3108 · Supported recipient countries

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-global-payouts-recipient-countries.md` → `raw/stripe-global-payouts-recipient-countries-2026-12-29.md`.

**For Supported recipient countries, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 Global Payouts guide Supported recipient countries to check the recipient country and currency for a US or UK sender. Request access to send private-preview currencies through the API. Check payout methods, arrival times and limits for both countries and the currency. Crypto-wallet payouts have a different country list (lines 9–21 and 31–153). The December 29, 2026 Recipient requirements matrix lists Bangladesh BDT for local bank and wire payouts and Brazil BRL for Pix without preview markers (lines 15, 35–36 and 44). Supported recipient countries places both currencies in private preview and restricts Pix to US senders (lines 17, 44 and 51). The discrepancy remains unresolved. Request preview access for both currencies before sending.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe’s November 7, 2026 Global Payouts guide Supported recipient countries listed 107 recipient countries. Bangladesh listed only USD in private preview, and Brazil listed BRL in private preview without a Pix qualification (lines 31–139, especially 42 and 48). On December 29, 2026, the table added 14 private-preview destinations, bringing the total to 121. Bangladesh added BDT alongside USD, and Brazil’s entry specified that Pix is limited to US senders (lines 31–153, especially 44 and 51). Both captures retain the US and UK sender scope, API preview access request and separate crypto-wallet country list (lines 9–21 in each). The December 29, 2026 Recipient requirements matrix omits preview markers for Bangladesh BDT and Brazil BRL Pix (lines 15, 35–36 and 44). That discrepancy remains unresolved. Follow the December 29 Supported recipient countries instructions to request preview access for both currencies and observe the US-sender-only Pix restriction (lines 17, 44 and 51).

Approved in the independent source review.

## S4276 · Dispute resolution rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-rules-disputes.md` → `raw/stripe-radar-rules-disputes-2026-12-29.md`.

**For Dispute resolution rules, what is the concrete task and what limits, prerequisites or decision points affect it?**

If your plan supports dispute prevention, write `Resolve dispute if {condition}` to have Stripe Radar automatically refund each incoming dispute that matches any rule. The 2026-12-29 example includes exactly 10 USD (lines 9 and 17–24). Use the disputed amount in supported currency units such as dollars, which can differ from the original payment amount. `currency` is the three-letter ISO code for the customer's payment currency. `card_brand` accepts `visa` or `mc`, while `network_reason_code` supports only Visa dispute codes. For Connect destination charges, a specified `on_behalf_of` takes precedence for `account` (lines 32–39).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the example said 10 USD or less and showed `<= 10.00`, but its breakdown used `< 10.00` (lines 17–22). On 2026-12-29, the breakdown also uses `<= 10.00`, explicitly including exactly 10 USD (lines 17–22). The payment `currency` description changed from “3-digit” to “three-letter ISO” and the prevention links moved from `prevention-preview.md` to `prevention.md` (2026-11-07 and 2026-12-29, lines 9, 37 and 45). Both guides require plan support for dispute prevention and describe automatic refunds when any rule matches (line 9 in each). The documentation edits do not establish a rollout or a change in rule execution.

Approved in the independent source review.

## S2906 · Diagnose connection issues with cloud storage

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-connection.md` → `raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-12-29.md`.

**For Diagnose connection issues with cloud storage, what is the concrete task and what limits, prerequisites or decision points affect it?**

For an existing Stripe Data Pipeline connection, check the destination’s configuration and permissions. On Google Cloud Storage, match the Dashboard bucket and project and verify the service account’s three listed roles. On Azure, match the container and onboarding identifiers. If using an app registration, verify that the Dashboard client secret exists and hasn’t expired and that the application has `Storage Blob Data Contributor` and `Reader and Data Access`. If using a shared access key, verify that it still exists. For either Google Cloud Storage or Azure, check provider status and contact Stripe Support if unresolved. On Amazon S3, attach the setup permission policy to `stripe-data-pipeline-s3-role` if missing. If only a table is missing, check `SUCCESS_File` or dataset freshness because non-API-backed tables may skip loads. The 24-hour example is specific to `exchange_rates_from_usd` (December 29, 2026, lines 11–25, 27–53, 55–66).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Azure instructions checked for a shared access key without distinguishing authentication methods. On December 29, 2026, they direct app registration users to verify the client secret’s existence and expiry and the application’s `Storage Blob Data Contributor` and `Reader and Data Access` roles. Only shared access key connections get the key check (November lines 35–39, December lines 35–47). The `exchange_rates_from_usd` example changed from 28 hours to 24 hours, without establishing a change in actual delivery timing. The `SUCCESS_File` and dataset freshness checks stayed the same (November line 58, December line 66). Google Cloud Storage checks, Azure container and onboarding checks, provider status and support guidance, and S3 policy attachment instructions also stayed the same (November lines 11–33, 41–54, December lines 11–33, 49–62).

Approved in the independent source review.

## S2930 · Import data from the Apple App Store®

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-import-external-data-connectors-apple-app-store.md` → `raw/stripe-data-import-external-data-connectors-apple-app-store-2026-12-29.md`.

**For Import data from the Apple App Store®, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Apple App Store connector to import financial reports daily into Stripe Revenue Recognition. You need active Apple Developer status, administrator access to App Store Connect and the Stripe Dashboard, at least one auto-renewable subscription sale including eligible introductory pricing, and the required permissions, notices and consents. Wait for Apple to generate at least one payment or financial report. Secure the one-time `.p8` download for a Finance-role API key and supply it with the Key ID, Issuer ID and Vendor Number (December 29, 2026, lines 7–49). Keep the Apple Developer Agreement current and accepted to allow syncing. After a successful import, allow approximately 24 additional hours for Revenue Recognition processing. Verify financial output using the linked example and avoid overlapping manual imports (December 29, 2026, lines 53–64).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both November 7, 2026 (lines 11–49 and 51–62) and December 29, 2026 (lines 11–49, 51–56 and 60–64) describe the same prerequisites, Finance-role key setup, daily fetch, connection monitoring and Apple Developer Agreement requirements. The November guide moves directly from connection management to syncing requirements (lines 55–60). The December guide clarifies that sync success confirms only the import, adds approximately 24 hours of Revenue Recognition processing after import beyond the daily fetch schedule, and directs readers to verify financial output and avoid overlapping manual imports (line 58). The captures establish a documentation change without dating any change in processing behavior.

Approved in the independent source review.

## S4261 · Free trial abuse prevention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-free-trial-abuse.md` → `raw/stripe-radar-free-trial-abuse-2026-12-29.md`.

**For Free trial abuse prevention, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure Stripe Radar to identify and block high-risk free trial starts before customers gain access. Stripe recommends Checkout Sessions in `subscription` mode for automatic detection without code changes, including trials using `subscription_data.trial_period_days`, `subscription_data.trial_end` or 100% off coupons. The `Subscriptions API` requires a one-time code change following a separate guide. The `Setup Intents API` and `Payment Intents API` use `radar_options.is_free_trial` (December 29, 2026, L15–33). After integration setup, enable Radar on payment methods saved for future use in Radar Settings, then Free trial abuse in Risk controls. Reviewing recent trial backtests before activation is optional (L35–41).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed `Setup Intents API` and `Payment Intents API` users to contact Stripe for help adding trial detection metadata (L33). On December 29, 2026, the guide instructed those users to identify trial starts with `radar_options.is_free_trial` (L33). Both captures retained automatic detection for Checkout Sessions in `subscription` mode, a one-time code change for the `Subscriptions API`, activation of Radar for saved payment methods before Free trial abuse, optional backtesting and the same blocked-trial monitoring queries (November 7 and December 29, 2026, L23–31, L35–65).

Approved in the independent source review.

## S4254 · Customer account activity

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-customer-account-activity.md` → `raw/stripe-radar-customer-account-activity-2026-12-29.md`.

**For Customer account activity, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s `POST /v2/signals/account_activities` from your back-end server to record registration attempts and every existing customer login attempt, including those without a risk evaluation. Reuse the customer ID across registration, login and payments and keep objects in the request’s environment. Create a fresh Radar Session shortly before reporting each attempt with Radar.js on the web or the Stripe iOS or Android SDK in native apps. If creation fails, send the customer’s IP in `client_details.data.ip` instead. The December 29, 2026 examples use `2026-12-16.preview`. A successful `AccountActivity` confirms recording only. Use a customer account evaluation for scores. (December 29, 2026, L9–22, L26–68, L76–82)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe instructed clients to create Radar Sessions with Stripe.js. On December 29, 2026, it specified Radar.js on the web and the Stripe iOS or Android SDK in native apps (both L20). The examples moved from `2026-10-28.preview` to `2026-12-16.preview` and switched from masked IDs to named placeholders. These example edits establish no required migration (November 7 and December 29, L29–42, L52–65). Both captures retain the same endpoint, customer and environment requirements, short-lived sessions, IP fallback, reporting of every login attempt and recording without a risk score (November 7 and December 29, L9–22, L26–68, L82).

Approved in the independent source review.

## S4529 · Onboarding for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-onboarding-experience.md` → `raw/stripe-stripe-apps-patterns-onboarding-experience-2026-12-29.md`.

**For Onboarding for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide directs developers to create an app, then design brief setup that includes authorization to connect users’ Stripe accounts to their product. If setup is required before use, show `OnboardingView` in the `onboarding` viewport with a primary action per step. It cannot be used for new feature guidance, promotions or large unrelated documents (L11–29). Launch after installation, through an in-app `onboarding` route descriptor or through an external deep link targeting `modal` (L31–39). Users can skip post-install setup. Gate the full-page router until setup is complete only if the entire app depends on it. Otherwise leave unaffected features accessible and prompt where needed (L49–89). Offer existing account holders sign-in and use `SignInView` if setup requires it. For external sign-in, collect credentials on the external site, never in the Dashboard, then redirect users back to the Stripe Dashboard (L95–102).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described post-install launch and deep links from the drawer, email or other sources, with query parameters for context (L29–33). December 29, 2026 specifies the `onboarding` route descriptor with `envParams` for drawer, settings and full-page launches, and the `modal` target with `app_`-prefixed parameters for external deep links (L31–46). It adds guidance for skipped setup, distinguishes app-wide routing checks from feature-specific prompts and documents return to the starting page or an optional `redirectOnComplete` value of `fullpage` after post-install onboarding (L49–93). Both captures direct developers to use `OnboardingView` for required pre-use setup and `SignInView` when setup requires sign-in, collect external credentials off the Dashboard and redirect users back to Stripe after sign-in (November L23–27, L35–44, December L25–29, L95–102).

Approved in the independent source review.

## S2910 · Analyze your data with AI

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-data-analyze-with-ai.md` → `raw/stripe-data-analyze-with-ai-2026-12-29.md`.

**For Analyze your data with AI, what is the concrete task and what limits, prerequisites or decision points affect it?**

To reconcile payouts or analyze business performance, use a Stripe account whose data you can view and an agent supporting Stripe plugins or MCP. Install the plugin and approve access, or use manual MCP setup for a client without the plugin. If your agent doesn’t offer a sign-in window, ask a developer or administrator to connect it with an agent API key. Never put secret keys in chat or unprotected files. Grant only Dashboard permissions you hold, with `Read` on `Data > Metrics`, `Data > Queries` and `Data > Reports` for the intended account. The agent might ask before running its selected tool (December 29, 2026 lines 9–36 and 42–50). The guide lists free `Queries API` use through February 23, 2027 and usage-based pricing from February 24, 2027 (line 40). Avoid dependencies on `stripe-bfcm-dashboard`. Its stated December 17, 2026 removal date predates the capture, which does not establish availability (lines 52–58).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide put the last free day for the `Queries API` on January 31, 2027 and the start of usage-based pricing on February 1, 2027. The December 29, 2026 guide moves those dates to February 23 and February 24, 2027 respectively (both line 40). December adds Black Friday and Cyber Monday dashboard instructions but warns against dependencies and gives a removal date of December 17, 2026, already past at capture. Availability is unconfirmed (November 7 lines 50–60, December 29 lines 52–66). The synchronous Stripe-defined metrics reference changes from `Analytics API` to `Metrics API` (November 7 line 60, December 29 line 76). Both guides retain plugin or manual MCP setup, account-specific read grants limited to existing Dashboard permissions and possible approval before tool execution (both lines 15–36 and 50).

Approved in the independent source review.

## S4443 · Component hierarchy constraints

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-component-hierarchy-constraints.md` → `raw/stripe-stripe-apps-component-hierarchy-constraints-2026-12-29.md`.

**For Component hierarchy constraints, what is the concrete task and what limits, prerequisites or decision points affect it?**

When composing a Stripe Apps UI extension, check each constrained component’s allowed parent and the viewport’s allowed roots. `FullPageView`, `DetailPage` and `ListPage` must be roots. `stripe.dashboard.fullpage` accepts those three and `FocusView`, while `onboarding` requires `OnboardingView`. Other viewports impose no root constraint of their own. Open `FocusView` beside the page in a fragment. Violations produce an error and crash the app in development. Production rendering continues without an error but may show a blank view or incorrect layout (December 29, 2026, L19–23, L29–42, L84–95).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe illustrated the `AccordionItem` parent rule and said `FullPageView` could serve as root only in `stripe.dashboard.fullpage` (L27–29, L71–75). On December 29, 2026, Stripe adds a parent table, lists `FullPageView`, `DetailPage`, `ListPage` and `FocusView` as permitted full-page roots, requires `OnboardingView` for `onboarding` and says other viewports do not constrain the root. It also explains how to open `FocusView` alongside the page in a fragment (L33–42, L84–95). Both captures require `AccordionItem` inside `Accordion` and `FullPageView` at root level. Both describe a development crash and possible blank or incorrect production rendering without an error (November 7 L17–21, L29, L73 and December 29 L19–23, L31, L86).

Approved in the independent source review.

## S4527 · Lists for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-lists.md` → `raw/stripe-stripe-apps-patterns-lists-2026-12-29.md`.

**For Lists for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

To display a collection in a Stripe app, create or reuse an app and review the UI components. Choose according to space, attributes per item and how users interact with rows (December 29, 2026, L15–28). For a dedicated browsing screen, render `ListPage` at the root without nesting it in `FullPageView`. Use `rowConfig.hrefKey` for links or `rowConfig.onPress` for activation. For a table within a larger page, use `DataTable` and call `navigateToAppRoute` from `onRowClick` if selecting a row should open details (L27–28, L43–49). For compact drawer lists, use `List` with `onAction`. Custom rows require a separate link or button for interaction (L26, L32–37).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe recommended `DataTable` for full-page lists with several attributes per item (L9, L22–23, L38). On December 29, 2026, Stripe recommends `ListPage` as the root of a dedicated collection screen, outside `FullPageView`, and `DataTable` for tables within larger layouts. The guide adds `rowConfig.hrefKey` and `rowConfig.onPress` for `ListPage` rows (L11–13, L27–28, L43–47). Both captures recommend `List` with `onAction` for compact drawer lists, separate links or buttons for custom rows and `navigateToAppRoute` from `onRowClick` for optional `DataTable` detail navigation (November 7 L22–23, L27–32, L40, December 29 L26–28, L32–37, L49).

Approved in the independent source review.

## S4306 · Reporting categories and types

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-reporting-categories.md` → `raw/stripe-reports-reporting-categories-2026-12-29.md`.

**For Reporting categories and types, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `BalanceTransaction.reporting_category` to classify Stripe balance transactions, including disputes, dispute reversals and failed refunds that share `type=adjustment`. For separate authorization and capture below the authorized amount, check the API version. Before `2025-03-31.basil`, sum the full authorization and uncaptured-amount reversal. Identify the reversal by `partial_capture_reversal` because `type=refund` also covers later refunds. From `2025-03-31.basil` onward, use the single captured-amount entry with no reversal. The guide gives conflicting classifications for Connect platform fee refunds and ends before the full category reference (December 29, 2026, L13–23, L46, L51–53).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described two entries for a partial capture after separate authorization without specifying an API version (L21–23). December 29, 2026 restricts that description to versions before `2025-03-31.basil` and documents one captured-amount entry with no reversal on that version or later (L21–23). The December table adds `transfer_refund` under `transfer_reversal` (both dates, L37). Both captures use `partial_capture_reversal` to distinguish an uncaptured-amount reversal from a later refund and retain the unresolved `fee` versus `platform_earning_refund` wording for Connect platform fee refunds (both dates, L17, L23, L46).

Approved in the independent source review.

## S4691 · Test offline payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-features-operate-offline-test-offline.md` → `raw/stripe-terminal-features-operate-offline-test-offline-2026-12-29.md`.

**For Test offline payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Terminal’s `simulatedOfflineModeConfiguration` to test connectivity failures with a working offline payments integration and a reader in a sandbox. Live mode is excluded. A non-default setting while connected to a live mode reader throws a `TerminalException` (December 29, 2026, L9–18). Tap to Pay on iPhone offline mode requires a physical iPhone. Neither this setting nor the simulated Tap to Pay reader can simulate offline mode for Tap to Pay on iPhone (L20). Configure SDK and independently connected smart reader failures separately. Mobile readers use the SDK setting. Choose `DISABLED` for real conditions, `OFFLINE_IMMEDIATE` for instant failure, `OFFLINE_TIMEOUT` for failure after 15 seconds or `OFFLINE_INTERMITTENT` for approximately 50% random failures (L24–34). Check `OfflineStatus` directly or subscribe to status updates (L48–70).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe’s November 7, 2026 Swift example declared `CustomOfflineDelegate` with `OfflineDelegate` alone and used `terminal(_:didChangeOfflineStatus:)` (L63–64). The December 29, 2026 example adds `NSObject` as the superclass and uses `terminal(_:didChange:)` (L63–64). Both captures retain the same sandbox restrictions, physical iPhone requirement for Tap to Pay on iPhone offline mode, failure modes, simulation toggle and SDK network status lookup (November 7 and December 29, 2026, L9–45, L50–58 and L65–70). The revised example does not establish a versioned SDK change or migration requirement.

Approved in the independent source review.

## S4766 · Stripe Terminal smart readers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-smart-readers.md` → `raw/stripe-terminal-smart-readers-2026-12-29.md`.

**For Stripe Terminal smart readers, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a Stripe Terminal smart reader by market and integration, then browse available hardware in the Dashboard. The 2026-12-29 overview lists 39 S710 markets without establishing account eligibility or rollout timing. Smart readers use the internet and support JavaScript, iOS, Android and React Native SDKs. Stripe also names BBPOS WisePOS, T600, S700/S710 and Verifone readers for server-driven integration (lines 9–22). Leave idle readers powered for midnight updates in the assigned location’s time zone. Unplugging overnight may defer an update until power-on. Reboot to check manually. The overview also describes a midnight PCI restart and morning POS disconnection (lines 24–28).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The S710 row grew from 24 markets on 2026-11-07 (line 17) to 39 on 2026-12-29 (line 17), adding AT, CH, CZ, DE, DK, ES, FI, IT, JP, LU, NL, NO, PL, PT and SE without removing any markets. The December overview now explicitly includes Germany and Japan. Neither capture establishes rollout dates or account eligibility. The Dashboard purchasing route, SDK and server-driven compatibility, internet communication, other reader market lists, automatic update conditions and daily restart guidance are unchanged in both captures (lines 9–16, 18–22 and 24–28).

Approved in the independent source review.

## S4783 · Cashback on card spend

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-cashback.md` → `raw/stripe-treasury-cashback-2026-12-29.md`.

**For Cashback on card spend, what is the concrete task and what limits, prerequisites or decision points affect it?**

To assess cashback on a purchase, check the card market, issuing network and merchant category. Stripe’s December 29, 2026 guide specifies 2% for eligible US Mastercard purchases and 1% for eligible EU Mastercard and UK Visa purchases (L9–L11). Excluded codes cover cash-like transactions, precious goods and high-risk resale, gambling and government payments (L25–L65). Stripe credits the funding financial account at settlement and reverses cashback on refunds or returns. Holding or transferring funds earns no cashback (L9). The separate stablecoin-backed card private preview offers 2% on eligible transactions credited to the stablecoin balance (L15–L17). View totals on Treasury or Cards and individual rewards in transaction details (L19–L21).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented only US and UK card cashback and referred to your financial account (L9–L11). On December 29, 2026, the guide also documented 1% for eligible EU Mastercard purchases and clarified that cashback goes to the financial account funding the card (L9–L11). Both captures retained 2% for eligible US Mastercard purchases, 1% for eligible UK Visa purchases, credit at settlement, reversal on refunds or returns, and no cashback for holding or moving funds (both L9–L11). The excluded merchant codes and separate 2% stablecoin-backed card private preview were unchanged (both L15–L17, L23–L65). The captures do not establish an EU rollout date.

Approved in the independent source review.

## S4535 · Waiting screens for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-waiting-screens.md` → `raw/stripe-stripe-apps-patterns-waiting-screens-2026-12-29.md`.

**For Waiting screens for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide says to create an app first, then use waiting screens to explain onboarding wait times, next steps and progress when users return to Stripe (L9–17). Keep wording concise and add a call to action only to advance onboarding or provide necessary context. Avoid taking users outside Stripe to connect to your account and explain the transition if it is necessary (L20–25). The example uses `ContextView`. For a full-page app, render the same content in `FullPageView` (L29).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide showed a `ContextView` waiting screen without specifying a full-page alternative (L29). The December 29, 2026 guide explicitly directs full-page apps to render the same content in `FullPageView` (L29). Both captures retain the same app prerequisite, advice on wait times, calls to action and external transitions, and `ContextView` JSX sample (November 7 and December 29, L9–25 and L31–82). The added instruction documents a view choice without establishing a runtime change.

Approved in the independent source review.

## S4245 · Account farming prevention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-account-farming.md` → `raw/stripe-radar-account-farming-2026-12-29.md`.

**For Account farming prevention, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how to detect coordinated account abuse at card payment time and block payments using custom Radar rules. Joining requires an eligible Radar Pro account and permission to manage Radar rules. Select **Join preview** under **Customer risk** in Dashboard’s Radar Overview and confirm. Joining alone enables no controls (L7–20). Consider legitimate sharing and account policies when interpreting risk. A shared signal can occur at normal risk. Blocking `highest` risk is an example, and Stripe recommends testing against past payments before enabling the rule (L24–40).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed Radar Pro users to request account farming preview access by email (L11–23). On December 29, 2026, Stripe documented joining and confirming in Dashboard under Radar Overview → Customer risk. It specified an eligible Radar Pro account and permission to manage Radar rules, and clarified that joining enables no risk controls (L11–20). Both captures describe the same card-payment evaluation, risk levels, single primary factor, example blocking rule and advice to test before enabling it (November 7 L9, L27–43 and December 29 L9, L24–40).

Approved in the independent source review.

## S4251 · Bot abuse prevention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-bot-abuse.md` → `raw/stripe-radar-bot-abuse-2026-12-29.md`.

**For Bot abuse prevention, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide describes using Radar Pro to block suspected bot-driven payments through Checkout integrations, advanced integrations or Radar Sessions. The bot risk control automatically blocks payments whose score exceeds the configured threshold without requiring custom rules. For custom logic, write rules using `:bot_score:`. View the score under **Risk scores** on the payment details page (L11, L25–L26, L30–L37). Scores range from 0 to 99. Higher scores indicate greater likelihood of bot activity without proving fraud or malice. Use the score for anti-bot or anti-scripting policies rather than as a standalone fraud signal (L15–L17).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe named Stripe Checkout, Custom Checkout, Radar Sessions and Web Elements for bot scoring and automatic blocking (L15, L30–L35). On December 29, 2026, it named Checkout integrations, advanced integrations and Radar Sessions (L15, L30–L35). The guides do not establish how the categories map or whether actual coverage changed. Both describe Radar Pro’s 0–99 bot likelihood score, caution against using it alone to judge fraud, and retain payment details access, custom `:bot_score:` rules and automatic blocking above the configured threshold (November 7 and December 29, L11, L15–L17, L25–L26, L30–L37).

Approved in the independent source review.

## S4253 · Customer abuse prevention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-customer-abuse-prevention.md` → `raw/stripe-radar-customer-abuse-prevention-2026-12-29.md`.

**For Customer abuse prevention, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Radar to decide whether to grant access, block high-risk trials or payments, or intervene as usage grows. For signup or login assessments, send customer information and a Radar Session. No payment method is needed. Allow access, require verification or block the attempt. Activity reporting can occur independently (December 29, 2026, lines 11–17). Assess trials when customers save a payment method. Enable one-click Dashboard controls or write custom rules using abuse risk attributes to block high-risk trials or payments (lines 19–29). Use customer risk levels to review or block payments through rules. Pay-as-you-go assessments can inform usage limits, prepayment requests or early invoices (lines 31–39).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both November 7, 2026 (lines 11–25) and December 29, 2026 (lines 13–37) describe signup and login checks, independent activity reporting, trial screening when saving a payment method, payment abuse detection, usage limits and early invoicing. December explicitly documents the Radar Session and customer information needed for access assessments, the absence of a payment-method requirement for those checks, access verification choices and one-click Dashboard controls (lines 13–23). It also describes updated customer risk assessments, payment rules using customer risk levels and account labeling (lines 35–39). November listed mid-cycle account review as an option (line 19), while December lists requesting prepayment instead (line 37). The revised list does not establish that account review became unavailable.

Approved in the independent source review.

## S4533 · Sign in template for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-sign-in.md` → `raw/stripe-stripe-apps-patterns-sign-in-2026-12-29.md`.

**For Sign in template for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create a Stripe app first. If the app requires sign-in, use `SignInView` and never ask users to share their full set of credentials with Stripe (December 29, 2026, L9–17). For a full-page app, check the user’s sign-in state before rendering the router. Until sign-in, render `SignInView` inside `FullPageView` instead of the routes so the check covers every app URL (L50–52, L61–79).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide ended with the basic `SignInView` example (L26–48). Both the November 7 and December 29, 2026 captures retain the conditional component requirement, app prerequisite, credential warning, onboarding suggestions and basic example (L9–48 in both). December 29 adds guidance to check sign-in before rendering the full-page router, show `SignInView` inside `FullPageView` until sign-in, and expect a compact display without the drawer header outside the drawer (L50–81).

Approved in the independent source review.

## S4521 · Communicating state for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-communicating-state.md` → `raw/stripe-stripe-apps-patterns-communicating-state-2026-12-29.md`.

**For Communicating state for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

After creating a Stripe app, use a `Toast` at the bottom of the screen for temporary feedback after a user action. It dismisses automatically after a short time or when the app closes. An action shortcut is optional. Stripe recommends fewer than four words on one line and sets a 30-character maximum. Use a `Banner` for unexpected system-level requirements, changes or issues that require user action. It can appear at any time, must explain the required action and requires an action to dismiss. Pass it to the `banner` prop of `ContextView` under the drawer header or place it above the related content in a full-page app (December 29, 2026, L11–18, L28–31).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described a `Toast` at the bottom of the app drawer and a `Banner` under its header (L17–18, L43). On December 29, 2026, the guide described the toast position as the bottom of the screen, retained the drawer banner position, specified the `banner` prop of `ContextView` and added placement above related content in full-page apps (L18, L31). Both captures recommend temporary feedback after user actions with an optional toast shortcut, fewer than four words on one line and a 30-character maximum. Both describe persistent banners for unexpected system-level matters requiring action, with an action needed for dismissal (November 7, L17–18, L28–42 and December 29, L17–18, L28–30).

Approved in the independent source review.

## S4857 · Send money to other financial accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-send-instant-transfers.md` → `raw/stripe-treasury-send-instant-transfers-2026-12-29.md`.

**For Send money to other financial accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Treasury guide describes sending money instantly from your financial account to another business’s Stripe financial account. Both businesses need Stripe profiles. Check the linked Availability page for geographic coverage (L7–L9). Start from Treasury or the recipient’s Stripe profile in the Dashboard, or use `stripe pay`. Before confirming in the CLI, review the returned fee and delivery timing because other routes can differ (L15–L22). Per-transfer limits are 1–50,000 USD, 1–50,000 USDC or 1–50,000 GBP (L26–L32).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers to `stripe pay` for instant transfers (L22). On December 29, 2026, Stripe clarified that the instant-transfer instruction covers transfers between financial accounts, warned that other `stripe pay` routes can have different fees and delivery times, and directed readers to review both before confirming (L22). Both captures describe instant transfers between businesses with Stripe profiles, the same Dashboard steps and per-transfer limits of 1–50,000 USD, 1–50,000 USDC or 1–50,000 GBP (November 7 and December 29, 2026, L7–L20 and L26–L32).

Approved in the independent source review.

## S4781 · Fee credits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-balance-rewards.md` → `raw/stripe-treasury-balance-rewards-2026-12-29.md`.

**For Fee credits, what is the concrete task and what limits, prerequisites or decision points affect it?**

To earn Stripe Treasury fee credits under the December 29, 2026 guide, a US business needs a combined end-of-day balance of at least 2,000 USD and USDC across its own financial accounts. An Australian business needs an end-of-day balance of at least 2,000 AUD in its financial account (L15, L20). Stripe calculates credits daily on the combined USD and USDC balance in the US or the AUD balance in Australia at an annual rate of 1% divided by 365 and issues them monthly (L16, L21). Stripe automatically applies credits to eligible fees. Businesses can view earned credits in Dashboard balances, and the Stripe Fee Credit Terms apply (L9, L23).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both Stripe Treasury captures use end-of-day balances for US and Australian eligibility (November 7 and December 29, 2026, L15, L20). On November 7, 2026, the guide required more than 2,000 combined USD and USDC in a US business’s financial account or more than 2,000 AUD in an Australian business’s financial account (L15, L20). On December 29, 2026, the guide includes exactly 2,000 in both markets and describes US eligibility using the combined balance across each business’s own financial accounts (L15, L20). The Dashboard link changed from `/settings/plans-and-fees/fee-credits` to `/balances` (both dates, L9). Both captures retain the same currency bases, 1% annual rate divided by 365 for daily calculation, monthly issuance, automatic application to eligible fees and Stripe Fee Credit Terms (both dates, L9, L16, L21, L23).

Approved in the independent source review.

## S4530 · Progress stepping for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-progress-stepping.md` → `raw/stripe-stripe-apps-patterns-progress-stepping-2026-12-29.md`.

**For Progress stepping for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide recommends creating an app first, then using `FocusView` for multi-step tasks to help prevent users from accidentally abandoning them (L9–13). In full-page apps, the view opens over the page so users keep their place (L18). Stripe suggests placing progress stepping components in the footer and using a primary `Button` for the final action (L17–19).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide moved directly from footer placement to the final action (L17–18). The December 29, 2026 guide adds that `FocusView` opens over a full-page app so users keep their place and links to create and edit flows (L18). Both captures give the same app creation prerequisite and recommendations for `FocusView`, footer placement and a primary final `Button` (November 7 L9–18, December 29 L9–19).

Approved in the independent source review.

## S4534 · Sign out for Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-apps-patterns-sign-out.md` → `raw/stripe-stripe-apps-patterns-sign-out-2026-12-29.md`.

**For Sign out for Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

After creating a Stripe App, give users a way to sign out. Stripe suggests placing a link below the content on every drawer page. For full-page apps, it recommends links both on the app settings page and in the full-page view because users without settings access cannot see the settings button in the `FullPageView` header (December 29, 2026, L9–20).

PASS · Q1 concerns signing users out of a Stripe App. Developers must first create an app and give users a way to sign out. Stripe suggests a link below the content on every drawer page and links on both the app settings page and the full-page view. Users without app settings access cannot see the settings button in the FullPageView header. The December 29, 2026 capture supports the task and prerequisite at L9–13 and the placement guidance and exception at L15–20.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe suggested a sign-out link below the content on every page without distinguishing view types (L15–18). On December 29, 2026, it limited that suggestion to drawer views and recommended links on both the app settings page and the full-page view because users without settings access cannot see the header settings button (L15–20). Both captures instruct developers to let users sign out of their app and list app creation as a prerequisite (November 7 and December 29, 2026, L9–13 in both).

PASS · Q2 concerns the change in sign-out link placement guidance. November 7, 2026, L15–18 suggested placement below the content on every page without distinguishing view types. December 29, 2026, L15–20 scoped that suggestion to drawer views and added both full-page placements to accommodate users without settings access. Both captures retain the instruction to let users sign out of the app and the app creation prerequisite at L9–13.

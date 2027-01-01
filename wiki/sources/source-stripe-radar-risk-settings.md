---
title: "Stripe — Risk Settings and Risk Controls"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/risk-settings"
raw_files:
  - "stripe-connect-radar-2026-12-29.md"
  - "stripe-radar-risk-settings-2026-12-29.md"
  - "stripe-connect-radar-2026-11-07.md"
  - "stripe-radar-risk-settings-2026-11-07.md"
  - "stripe-radar-risk-settings-2026.md"
tags: [stripe, radar, risk-settings, risk-controls, fraud, adaptive-3ds, fraudulent-dispute, early-fraud-warning, risk-score]
---

## December 29, 2026 · Use Radar with Connect

For direct charges, Stripe applies the collecting connected account’s Radar configuration and rules by default. A Connect platform that solely controls the connected account can apply its own rules instead of or alongside the account’s rules.

- Radar screens external charges only. It excludes fund transfers between Stripe accounts. For transferred charges, including destination charges and separate charges and transfers, only the collecting platform’s configuration and rules apply.
- A platform that pays its connected accounts’ fees can choose Radar Lite for their direct charges in place of their individual tiers. Stripe charges Radar account fees to the platform and bases transaction fees on the collecting account’s rate. A collecting platform can pass Radar fees on by reducing the transfer amount.
- Configure transaction risk protection in the connected account’s Stripe Dashboard for accounts with full access, or on the platform Dashboard’s Connect page for Express accounts and accounts without Dashboard access. Direct charges appear only in the connected account’s Dashboard for full access, in both Dashboards for Express access and only on the platform’s Connect page for accounts without access. Transferred charges appear only on the platform’s Connect page.

On November 7, 2026, the Connect guide said only the collecting connected account’s rules applied to direct charges and listed that account without qualification in all three Dashboard scenarios (lines 13, 38–42). On December 29, 2026, the guide identifies that arrangement as the default in both the prose and all three rows. It explicitly allows a platform that solely controls the account to replace or supplement the account’s rules with platform rules (lines 13, 38–42). This resolves the earlier ambiguity about whether platform rules can apply. The edit establishes neither a rollout date nor shared-rule precedence. External-charge screening, transferred-charge rules, the Radar Lite fee condition and Dashboard visibility remain unchanged (both dates, lines 9, 14, 18, 38–43).

Evidence — [[raw/stripe-connect-radar-2026-12-29|Use Radar with Connect, December 29]] · Lines 9–18 cover screening, charge types and Radar Lite. Radar fees, line 22, covers billing. Radar configuration for a connected account, lines 24–32, and Radar behavior, lines 34–43, distinguish configuration, default rules and charge visibility.

## December 29, 2026 · Risk setting and risk controls

Stripe Radar lets Dashboard users on supporting plans adjust payment blocking thresholds and gradually enforce supported risk controls. The December guide distinguishes customer-initiated returns from bank-initiated returns and describes private-preview bank scoring and rerouting.

- First enabling a risk setting permanently disables the default classic high-risk block rule. Custom rules remain effective. A custom Fraudulent dispute threshold outside the presets puts the account in Manual mode.
- For supported controls, 0% allocation reports matches without enforcement by that control. Other rules and controls can still act. Retries for the same transaction stay in the same bucket.

On 2026-11-07 the guide listed cards, ACH Direct Debit and SEPA Direct Debit for the fraudulent dispute score and described custom blocking (lines 125–131). On 2026-12-29 it retained those methods, distinguished customer-initiated bank returns from card disputes and documented private-preview bank scoring, rerouting and a separate bank-initiated return score (lines 135–159). December added gradual rollout for supported controls (November lines 43–49, December lines 43–59). The early fraud warning wording changed from **Balanced** to the existing preset name **Balance risk and revenue**, retaining **Maximize protection** (November lines 17–19, 67, December lines 17–19, 79).

Evidence — [[raw/stripe-radar-risk-settings-2026-12-29|Risk setting and risk controls, December 29]] · Lines 28–57 cover blocking preferences and traffic allocation. Lines 135–159 distinguish return scores and rerouting. Lines 161–176 cover classic risk and permanent default-rule retirement.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

[[stripe]] Radar’s Dashboard risk settings tune protection thresholds on supporting plans. The 2026-11-07 guide documents two additional controls, a distinct fraudulent payment score for cards, and direct-charge options for solely platform-controlled connected accounts. The 2026-05-10 guide preserves the earlier Fraud Teams migration and control scope.

## Risk Settings (3 presets)

| Setting | Priority |
| --- | --- |
| Maximize protection | Prioritize blocking payments likely to receive early fraud warnings |
| Balance risk and revenue | Balance fraud protection with tolerating some risk |
| Maximize revenue | Prioritize revenue by blocking high-risk payments |

The change modal projects fraud blocked and payments accepted from the previous four months of payment data. On a supporting plan, a Dashboard operator can choose a preset or backtest and set a custom Fraudulent dispute blocking threshold. A custom threshold that matches no preset puts the account in **Manual mode**. Custom rules continue to apply independently. The card-only dynamic control can temporarily block additional elevated-risk payments.

**Default block rule migration.** The May guide says existing Radar for Fraud Teams users could change blocking preferences through risk settings starting March 1, 2026. Selecting a risk setting disables the default high-risk block rule based on classic risk and prevents re-enabling that rule. The classic score remains usable in eligible custom rules. November omits the May Fraud Teams wording from the custom-threshold and score-rule instructions and conditions risk settings on plan support.

**Plan boundaries.** The November risk-settings guide places the Fraudulent card payments control on Standard and above. The separate November [[source-stripe-radar-how-it-works|plan matrix]] lists transaction risk scores, risk preferences, custom rules and Adaptive 3DS on Plus and Pro, and dynamic thresholds on Pro. The captures give no equivalence between the May and November plans or universal eligibility for the custom Fraudulent dispute threshold.

## Risk Controls

| Control | Documented scope |
| --- | --- |
| Fraudulent card payments | November adds this card-only control on Standard and above. It blocks payments likely to be fraudulent even when a resulting dispute or early fraud warning is unlikely. The risk setting determines the threshold. Dashboard monitoring and backtesting are documented. |
| Fraudulent dispute | Blocks payments likely to result in fraudulent disputes. The guide describes an eligible custom threshold and backtesting. May explicitly names Fraud Teams. |
| Early fraud warning | Uses the card-only early fraud warning score. May lists Maximize protection only. November lists Balanced and Maximize protection. Stripe recommends the control for applicable card-brand monitoring, including VAMP. |
| Adaptive 3DS | Uses machine learning to authenticate medium-risk payments. An issuer can challenge the customer. Fraud-dispute liability typically shifts to the issuer after successful 3DS authentication. Compliance-required 3DS, including SCA, can still activate with adaptive 3DS disabled. The authentication fraud-prevention control is unavailable in sandboxes in the November guide, which replaces May’s wording about testing environments. |
| Dynamic risk thresholds | November adds temporary card-only blocking of additional elevated and high-risk payments during detected fraud pressure. The control returns to the default threshold when the threat is no longer detected. It uses a manually configured threshold when that threshold blocks more. The separate November plan matrix lists this feature on Pro. |
| Fraudulent non-card payments | The control blocks high-risk transactions. May says auto-enabled by default for non-card local payment methods. November says enabled for supported methods and routes to the method-specific guide [[source-stripe-radar-supported-payment-methods]], which places default high-risk controls on Standard and above and conditions custom settings on plan. |

## Radar Scores and Risk Levels

| Numerical score | Range and method scope | Custom-rule attribute on an eligible plan |
| --- | --- | --- |
| Fraudulent payment | 0–99, cards only, November guide. Estimates likely fraud even if no fraudulent dispute or early warning follows. | `:fraudulent_payment_score:` |
| Fraudulent dispute | 0–99, cards, ACH Direct Debit and SEPA Direct Debit. Estimates likelihood of a fraudulent dispute. | `:fraudulent_dispute_score:` |
| Early fraud warning | 0–99, cards only. Estimates likelihood of an early fraud warning. | `:early_fraud_warning_score:` |
| Classic risk | 0–99. Adjustment applies to cards, ACH Direct Debit and SEPA Direct Debit. Estimates likelihood of a fraudulent dispute or early warning. | `:risk_score:` |

The classic score can appear when no fraudulent dispute or early fraud warning score is available or when a block used classic risk. It contributes to the Dashboard overall risk level when visible. The deprecated feature is the default high-risk block rule. Eligible custom rules can still use the score after risk settings are enabled.

The Dashboard overall level is the maximum among the fraudulent dispute, early fraud warning and classic scores that factored into the decision. The `:risk_level:` rule attribute reflects classic risk alone. In November’s descriptions, Normal indicates fewer signals and does not establish legitimacy, Elevated indicates more signals and does not establish fraud, and Highest indicates the strongest signals associated with the score’s outcome.

The May risk-settings guide documents a private-preview Checkout bot score (0–99, `:bot_score:`). The separate [[raw/stripe-radar-bot-abuse-2026-11-07|2026-11-07 bot abuse guide]] attributes the bot risk control and score to Radar Pro and lists Stripe Checkout, Custom Checkout, Radar Sessions and Web Elements. Both dated bot guides describe the score as an estimate that a bot made the payment. Fraud likelihood is a separate signal.

## Connect Direct-Charge Controls

The November guide says platform Radar rules apply to payments made to the platform, including where the platform is the merchant of record. For direct charges where the connected account is merchant of record, the following Dashboard management options are documented for accounts controlled solely by the platform.

| Management option | Effect |
| --- | --- |
| Only connected accounts | The connected account manages its own rules, settings and plan. A platform that pays its connected accounts’ fees can override their plans with Radar Lite. |
| Only my platform | The platform manages Radar and overrides connected-account rules. Connected accounts can see when a platform rule blocks a payment but cannot see the platform rules or manage Radar. |
| Both my platform and connected accounts | Radar evaluates their rules as one set, starting with platform rules. Rule-action ordering allows an allow rule from either party to override a block rule from the other. |

If the platform changes the connected account’s plan to Radar Lite or chooses platform-only management, it can grant the connected account view-only Dashboard access to outcomes. For wider Connect risk tooling, see [[source-stripe-radar-for-platforms]].

> [!warning] Dated shared-rule guidance
> The [[source-stripe-radar-for-platforms|2026-05-10 Radar for Platforms guide]] says platform rules run first and have priority when both parties' rules match, yet gives an example where a connected-account rule can still block or review after a platform allow. The 2026-11-07 risk-settings guide describes a single rule set and explicitly lets an allow from either party override the other's block, with platform rules evaluated first. The guides leave live shared-rule precedence unresolved.

### November 2026 Radar with Connect

This November 7, 2026 Connect guide scopes [[stripe-radar#Radar for Platforms|Radar’s Connect screening]] to external charges and excludes transfers of funds between Stripe accounts. Its charge matrix attributes direct-charge rules to the collecting connected account and transferred-charge rules to the collecting platform for destination charges and separate charges and transfers. A platform that pays its connected accounts’ fees can choose Radar Lite instead of their individual tiers for direct charges. [Connect raw lines 5–18.](../../raw/stripe-connect-radar-2026-11-07.md#L5-L18)

> [!warning] Direct-charge rule scope
> The Connect guide’s direct-charge description says only the collecting account’s configuration and rules apply and gives no management-mode condition. The separate Risk Settings capture describes platform-only overrides and shared evaluation for direct charges where the connected account is merchant of record and controlled solely by the platform. In the shared mode, the platform’s rules are evaluated first and an allow from either party overrides the other’s block. The captures leave behavior where the two descriptions overlap unresolved. [Connect raw lines 11–18](../../raw/stripe-connect-radar-2026-11-07.md#L11-L18) and [Risk Settings raw lines 158–186.](../../raw/stripe-radar-risk-settings-2026-11-07.md#L158-L186)

Stripe charges Radar **account** fees to the platform. The Radar **transaction** fee rate comes from the account that collected the payment. A platform that collects and then transfers a payment can pass the Radar fees on by reducing the transfer amount. [Connect raw lines 20–22.](../../raw/stripe-connect-radar-2026-11-07.md#L20-L22)

| Connected account’s Dashboard access | Where transaction-risk protection is configured | Where its direct charges are visible |
| --- | --- | --- |
| Full Stripe Dashboard | Connected account Dashboard | Connected account Dashboard only |
| Express Dashboard | Platform Dashboard Connect page | Both Dashboards |
| No Dashboard access | Platform Dashboard Connect page | Platform Dashboard Connect page only |

The guide’s transferred-charge row lists visibility in the platform Dashboard Connect page only. [Connect raw lines 24–43.](../../raw/stripe-connect-radar-2026-11-07.md#L24-L43)

## Related Pages

- [[stripe-radar]] — risk settings, scoring and platform controls
- [[source-stripe-radar-risk-evaluation]] — payment risk outcomes
- [[stripe-3d-secure]] — 3DS adaptive authentication
- [[source-stripe-radar-how-it-works]] — dated plan comparison
- [[source-stripe-radar-supported-payment-methods]] — method and plan boundaries
- [[source-stripe-radar-bot-abuse]] — May 2026 Checkout bot-scoring guidance
- [[source-stripe-radar-for-platforms]] — platform risk tooling

## Raw Sources

- [[raw/stripe-connect-radar-2026-12-29|December 29, 2026 · Use Radar with Connect]]

- [[raw/stripe-radar-risk-settings-2026-12-29|December 29, 2026 · Risk setting and risk controls]]

- [[raw/stripe-radar-risk-settings-2026-11-07|Stripe Radar risk settings and controls captured 2026-11-07]]
- [[raw/stripe-radar-risk-settings-2026|Stripe Radar risk settings and controls captured 2026-05-10]]
- [[raw/stripe-connect-radar-2026-11-07|Use Radar with Connect captured 2026-11-07]]

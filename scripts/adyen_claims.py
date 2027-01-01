"""Advisory checks on reader-visible claims in a single Adyen evidence pair.

Questions are bound by the guide's body. Check each relevant field in isolation.
A historical statement is cleared by an explicit correction in the dated note.
A reciprocal caption is checked again on the actual owner row in a merged diff.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

if __package__:
    from .adyen_ingest_checks import plain
else:
    from adyen_ingest_checks import plain


@dataclass(frozen=True)
class Rule:
    name: str
    fields: str
    anchor: str
    claim: str
    question: str
    qualified: str = ""
    scope: str = ""
    earlier: str = ""


# Anchors are substrings of normalized evidence, excluding collection metadata.
# Conditions on adjacent instructions must stay in their own operation's scope.
SOURCE = (
    Rule("capture_edit", "answer_2 change answer_1", "apple pay for flutter",
         r"on \d{4}-\d\d-\d\d,? adyen (?:added|introduced|launched)",
         "Does this date establish the edit or only when the additional entries were captured?"),
    Rule("simulator_scope", "current", "use the adyen payment simulator to verify", r"simulator",
         "What is verified with Adyen? Does this reproduce the FPX app or website journey?",
         r"(?:without|does not|cannot)[^.]{0,52}(?:fpx app|app or website|fpx shopper journey)", "online banking malaysia"),
    Rule("direct_test", "current", "with an issuer id that is available", r"(?:direct|fpx).{0,50}test",
         "For direct testing, which regional issuer IDs are available? Where is test status checked?",
         r"issuer id.{0,165}(?:country|region).{0,170}customer area", "online banking malaysia"),
    Rule("redirect_action", "current answer_1 history", '"resultcode"', r"redirectshopper (?:action|redirect)",
         "Is RedirectShopper the response resultCode? What value belongs to action.type?",
         r"resultcode.{0,70}redirectshopper.{0,100}action\.type|redirectshopper.{0,90}resultcode.{0,120}action\.type",
         "redirectshopper"),
    Rule("token_lookup", "history", "/listrecurringdetails", r"api response.{0,48}(?:not|never).{0,25}(?:yield|give|return)",
         "Does the earlier denial cover all API responses despite the alternative token lookup?",
         r"(?:api response|initial /payments).{0,300}(?:listrecurringdetails|lookup)|listrecurringdetails.{0,240}api response"),
    Rule("provider_scenario", "current history", "test card numbers depending on", r"provider.(?:specific|dependent) simulator",
         "Are the test card numbers provider-specific, or do the amount endings also vary by provider?",
         r"(?:test card|amount end).{0,210}(?:neither|no provider|not (?:the |provider)|single|without|same table)", "# gift cards drop-in integration"),
    Rule("gift_order_trigger", "current answer_1 answer_2", "cancels the gift card payment in drop-in",
         r"shopper cancel\w*.{0,35}drop-in", "What exactly did the shopper cancel in Drop-in? Distinguish expiry.",
         r"(?:shopper cancels|cancellation of) (?:the |a )?gift.card (?:payment|transaction) in drop.in"),
    Rule("gift_remainder", "history", "pay the rest with another payment method", r"merchant can use another payment method",
         "Does the shopper or merchant pay the remainder?",
         r"(?:shopper|merchant).{0,160}(?:rest|remainder|remaining amount).{0,110}(?:shopper|merchant)|shopper.{0,65}(?:rest|remainder)"),
    Rule("gift_cancel", "current", "called when the shopper cancels the gift card transaction",
         r"(?:gift.card cancellation requests|cancelorder)", "When is the merchant required to send /orders/cancel?",
         r"shopper cancels.{0,120}(?:/orders/cancel|cancelorder)|cancelorder.{0,120}shopper cancels"),
    Rule("partial_handlers", "current change answer_2", "if you accept partial payments, you must implement",
         r"(?:advanced|/payments).{0,95}(?:order|additional api calls|merchant.managed)",
         "Separate the balance check from order handlers conditional on accepting partial payments.",
         r"(?:if|when|only).{0,56}accept.{0,15}partial payments|(?:for|with|advanced) partial payments.{0,80}order", "# gift card component"),
    Rule("error_message", "answer_1", "inform the shopper that there was an error processing",
         r"(?:explain|show|tell).{0,36}(?:using|with) refusalreason",
         "Separate the processing error shown to a shopper from the refusalReason in the response."),
    Rule("test_dpan", "answer_2", "native android and chrome on android", "dpan",
         "Name both supported Android test environments for DPAN.", r"native android.{0,45}chrome"),
    Rule("wallet_request", "current change", "google pay already gives returning shoppers",
         r"\b(?:the|a) token request lacks", "Is this a one-click payment using a stored token or a request to create one?"),
    Rule("wallet_actor", "answer_1 answer_2", "google pay already gives returning shoppers", "cryptogram",
         "Who confirms the payment and who generates its cryptogram?",
         r"google pay (?:then )?(?:generat|creat)|cryptogram.{0,50}(?:generated|created) by google pay"),
    Rule("later_model", "current", "recurringprocessingmodel: the recurring payment type",
         r"(?:later|subsequent).{0,140}contauth", "Which recurringProcessingModel is required on each later /payments call?",
         r"(?:later|subsequent).{0,200}recurringprocessingmodel.{0,80}cardonfile", "gopay"),
    Rule("storage_scope", "answer_2", "to create a token, include", r"require (?:the )?initial storage",
         "Is initial storage required for recurring token creation or for every redirect payment?",
         r"initial storage.{0,68}(?:for recurring|to create a token|for token creation)", "gopay"),
    Rule("announcement", "answer_1 change", "mobilepay will be renamed", r"on \d{4}-\d\d-\d\d,? adyen announced",
         "Which date is the scheduled rename? Does the capture identify the date of announcement?"),
    Rule("translation", "answer_1", "pass translated text", r"(?:supply|provide|pass) translat",
         "When is translated text needed?", r"(?:if|when|to (?:display|show)).{0,65}(?:language|translat)|supply translations yourself"),
    Rule("button_submit", "current answer_1 answer_2", "submit the payment from your own button",
         r"(?:custom|own) (?:pay(?:ment)? )?button", "When showPayButton is false and the merchant submits, what stays visible?",
         r"showpaybutton.{0,30}false.{0,75}submit|submit.{0,80}showpaybutton.{0,30}false"),
    Rule("test_authorisation", "answer_1", "chargeback flow starts after the test payment",
         r"chargeback.{0,30}returns authorised", "Which request returns Authorised and when does the chargeback begin?", scope="web drop-in integration"),
    Rule("initial_capture", "current answer_1 answer_2 caption history", "unclaimed amount after an initial capture",
         r"multiple.partial captures", "After which capture is the unclaimed balance protected from automatic cancellation?",
         r"(?:initial|first) (?:partial )?capture"),
    Rule("risk_scope", "history", "paypal requires merchants in specific verticals", r"(?:requires?|required).{0,140}paypalrisk",
         "Is the context obligation limited to specific verticals and marketplaces?", r"specific verticals"),
    Rule("defence", "history", "we do not know to which seller", r"must.{0,36}defend disputes",
         "Must the platform implement dispute handling or defend every dispute?",
         r"(?:not|whether|choose|decision).{0,95}defend|defend.{0,100}(?:not|optional|decide)"),
    Rule("business_email", "history", "use a generic company email", r"generic company email.{0,120}(?:appear|receipt)",
         "Why is a generic address recommended? Distinguish account reconfiguration from receipt visibility.",
         r"(?:generic|address).{0,240}(?:configur|chang|employee|leaves)"),
    Rule("mandate_minimum", "current answer_1", "count has to be provided and should be",
         r"require.{0,16}count of at least (?:one|1)", "Is supplying count mandatory while the minimum is recommended?"),
    Rule("reference_pair", "current answer_1", "pix.originalamountvalue", r"different psp reference",
         "Compare the response PSP reference to the webhook. Which reference does the request carry?",
         r"(?:pending|response)[^.]{0,110}webhook.{0,80}psp reference|webhook.{0,120}response.{0,65}psp reference"),
    Rule("amount_unit", "current history", "pix.originalamountvalue", r"minor units",
         "Do the captures specify the example denomination or only numeric values and currency?",
         r"(?:neither|does not|no |not specify).{0,80}(?:unit|denomination)"),
    Rule("mandate_timing", "answer_1", "send a mandate confirmation", r"before debit[^.]{0,450}and send",
         "Separate pre-debit collection from acceptance and sending the confirmation. Is that deadline stated for all three?"),
    Rule("voucher_cancel", "current answer_2", "cancels the meal voucher payment in drop-in",
         r"cancellation (?:cancels|or expir)", "What does the shopper cancel in Drop-in? What causes expiry?",
         r"cancels the meal.voucher payment"),
    Rule("voucher_callback", "answer_1", "cancels the titres-restaurant meal voucher transaction",
         r"cancelorder.{0,70}(?:cancel|shopper)", "Which transaction triggers the Advanced cancelOrder callback?",
         r"cancelorder.{0,130}voucher transaction"),
    Rule("shopper_result", "current answer_1", "use the resultcode from the /payments response",
         r"display (?:the )?(?:/payments )?resultcode", "Should the shopper see the payment result or the raw API code?"),
    Rule("order_outcomes", "current", "when the authorized payments cover the full amount",
         r"sessions", "When does ORDER_CLOSED permit fulfillment? What happens to the partial payments on expiry?",
         r"order_closed.{0,90}true.{0,230}(?:expir|unpaid).{0,150}false", "titre"),
    Rule("cancel_handler", "history", "onordercancel(order)", r"onordercancel cancels",
         "Who sends the cancellation request after the callback?",
         r"onordercancel.{0,165}(?:merchant|request).{0,100}(?:cancel|request)"),
    Rule("webhook_readiness", "answer_1", "able to receive the recurring tokens life cycle",
         r"must receive recurring token", "Does the prerequisite require server readiness or actual event delivery?", scope="twint"),
    Rule("new_integration", "answer_2", "upi collect for new merchant integrations",
         r"new.merchant collect", "Does this restriction cover new integrations by existing merchants?"),
    Rule("rotation", "answer_1", "if you want to rotate payout", r"(?:add|create) (?:the |a )?replacement",
         "Does every removal require a replacement, or only rotation?", r"rotat\w*.{0,65}replacement"),
    Rule("test_fixture", "current answer_1", "only use these bank account details in your test environment",
         "test", "Which successful-flow bank data must be used only in TEST?",
         r"successful.{0,85}(?:only in|test.only)|only.{0,65}test.{0,85}successful", "rotate payout"),
    Rule("outside_country", "current answer_1", "geographic restrictions when using a bank account",
         r"geographic|lifting fees|hong kong", "Which country mismatch may impose geographic restrictions?",
         r"outside.{0,90}(?:country|legal entity)|(?:country|legal entity).{0,70}outside", "rotate payout"),
    Rule("fixture_scope", "history", "only use these bank account details in your test environment",
         r"success/failure.{0,48}test.environment", "Under which table is the explicit TEST-only restriction printed?",
         r"successful flow.{0,190}(?:unsuccessful|failure)", "rotate payout"),
    Rule("wire_availability", "change", "czechia | czk | wire", r".",
         "Does the Czech support overview agree with the CZK wire cutoff and statement tables?",
         r"czk.{0,150}wire|wire.{0,120}czk", "czech republic | czk | regular", earlier="czechia | czk | wire"),
    Rule("future_request", "answer_2", "be within 30 days", r"both require a future execution date",
         "When is scheduling optional and when is executionDate.date required?", scope="executiondate.date"),
    Rule("nested_review", "answer_1", "review.numberofapprovalsrequired", r"optional review\.numberofapprovalsrequired",
         "Which review object is optional? Check the required nested count and approval if review is requested."),
    Rule("booking_debit", "current answer_1", "track the transfer request through webhooks",
         r"booking or debit", "Through which booking and deduction events does webhook tracking continue?"),
    Rule("priority_retry", "current answer_2", "when you specify multiple priorities", r"priorit(?:ies|y)",
         "Which priority is tried first, and what happens when that route is unavailable?",
         r"(?:first (?:listed |supplied |specified |requested )?(?:option|priority|entry)|tries the first).{0,150}(?:retr|next)", "third-party bank account"),
    Rule("save_card", "current", "not fully pci compliant or want to make recurring payouts",
         r"(?:saved cards|recurring)", "When are saved tokenized details mandatory even for full PCI compliance?",
         r"mandatory.{0,105}recurring|recurring.{0,95}(?:must|require|mandatory)"),
    Rule("card_destination", "answer_1", "transfer funds to mastercard or visa cards",
         r"post /transfers", "Which third-party card networks does this request support?",
         r"third.party.{0,50}(?:mastercard|visa)"),
    Rule("onboarding_intent", "history", "who want to accept in-person payments",
         r"individual users accepting in.person", "Do individual users already need to take payments or intend to?",
         r"want to accept|intend.{0,25}accept"),
    Rule("commission_exclusions", "current", "exclude the tip and the surcharge", "configure exclusions",
         "Which amounts can Support exclude from each commission calculation?", r"exclude.{0,50}tip.{0,40}surcharge"),
    Rule("automatic_store", "answer_1", "automatically when processing through stores", "at least one rule",
         "Which store-based processing and automatic allocation conditions make a profile necessary?",
         r"through stores.{0,185}automatic|automatic.{0,130}through stores"),
    Rule("dcc_example", "current answer_1", "book dcc markups", r"commission",
         "Does the standalone DCC example include the commission field marked required in the table?",
         r"dcc.{0,115}(?:omit|without|missing)|(?:omit|without).{0,100}dcc", "# create split configuration profiles"),
    Rule("ratio_setting", "answer_2", "if the associated store processes multiple partial",
         r"prohibit proportional refunds|does not prohibit issuing a proportional refund",
         "Is the restriction on the splitLogic.refund setting or on giving a refund? Identify the store condition."),
    Rule("dcc_limits", "current answer_1 answer_2", "surcharges can only be configured for payments initiated",
         r"(?:split|surcharge)", "For which channels is DCC markup a pilot, and which payment origins support surcharge instructions?",
         r"(?=.*(?:in.person surcharg|surcharg[^.]{0,85}in.person))(?=.*initiat)(?=.*australia)(?=.*new zealand)", "you must send all existing split instructions"),
    Rule("patch_objects", "answer_2", "you must send all existing split instructions",
         r"all conditions and all existing split instructions",
         "Which PATCH resets omitted conditions and which PATCH requires resending all split instructions?",
         scope="you must send all conditions"),
    Rule("sdk_remainder", "history", '"remainder": "addtoliableaccount"', r"remainder: addtoliableaccount.{0,50}sdk examples omit",
         "Check each earlier add-rule SDK example. Do they actually omit the remainder instruction?",
         r"remainder.{0,155}(?:all retained|all include|all specified|every|each|all set)"),
    Rule("download_exception", "answer_1", "downloadable statements are not required if",
         r"(?:omit|skip) downloads only if", "Does the sufficient EU download exception establish necessity?"),
    Rule("prepaid_actor", "answer_2", "for prepaid card programs", r"prepaid programs.{0,25}need on.demand",
         "Which platform must give which users on-demand access to all their card transaction information?"),
    Rule("resubmission", "answer_2", "changes that do not impact the description", r"changes unaffected by",
         "Which changes do not affect the product description or marketing? Check the direction of the exception."),
    Rule("regional_channels", "answer_1", "platforms shall include on their webpage or application",
         r"uk|ireland", "Where must the UK role be explained and what access condition triggers the Irish statement?",
         r"(?=.*(?:webpage|website).{0,40}(?:app|application))(?=.*(?:based in ireland|from ireland))",
         "any webpage on the platform"),
    Rule("advance_prohibition", "answer_1 answer_2", "do not make reference or compare to other loan products",
         r"(?:avoid|restrict) references", "Are both references and comparisons prohibited? What does product identification allow?"),
    Rule("advance_disclosures", "answer_1 answer_2", "wherever you promote merchant cash advances",
         r"(?:banner|prominent|purchase)", "Separate the required purchase statement from the linked not-a-loan disclosure and its placement.",
         r"(?=.*(?:linked|language for merchant))(?=.*(?:banner|highlighted box))(?=.*(?:purchase|statutory))"),
    Rule("credit_check", "history", "materials must not require a consumer credit check",
         r"implying a credit check", "Is requiring a credit report or check prohibited as well as implying one?",
         r"credit check.{0,150}(?:report|requiring)|requir.{0,90}credit report"),
    Rule("reporting_threshold", "history", "the platform, acting reasonably, cannot resolve",
         "unresolved user support", "Check reasonableness, incident severity, and actual or constructive awareness for each reporting trigger.",
         r"(?=.*reasonabl)(?=.*(?:aware|known|know))(?=.*(?:incident|breach))"),
    Rule("service_exclusivity", "history", "let the user request any of the financial services",
         "request only", "Does offering every agreed service prohibit all other requests?",
         r"(?:request|services?).{0,140}(?:general prohibition|exclusive|not restrict|does not limit)|(?:summary|incorrect).{0,70}requests as limited"),
    Rule("buyback_amount", "answer_1", "minimum amount, target or schedule", "prescribe a buy.back amount",
         "Which minimum, target or schedule must neither be set nor suggested?"),
    Rule("buyback_date", "answer_2", "minimum amount, target or schedule", r"buy.backs remain optional",
         "Does the prior guide address buy-backs, or is optionality first documented later?"),
    Rule("irish_consent", "current answer_1", "prompt the user to provide their consent",
         r"tick.box consent", "Does the platform prompt for consent before binding or guarantee it?",
         r"prompt.{0,80}consent|tick.box consent requirements"),
    Rule("terms_examples", "history", "relevant terms", r"offer terms, including",
         "Which offer terms are examples? What does the Canadian fee requirement mandate?",
         r"(?=.*examples)(?=.*canad)", "capital offer"),
    Rule("advance_terms", "current", "minimum amount, target or schedule", "advance",
         "Check debt language, direct and indirect fees, and prior written discount approval.",
         r"(?=.*indirect)(?=.*discount)(?=.*(?:debt|receivables))"),
    Rule("general_ui", "overview", "must comply with the general user interface",
         "general capital ui", "Is the prerequisite general financial product UI guidance or only Capital guidance?"),
    Rule("reporting_duty", "answer_2 change", "capital funds and payments: inform your users in real time",
         r"(?:described|discussed) real.time payouts", "Did the earlier guide require real-time notices? Which new events are explicit now?"),
    Rule("origin_value", "answer_2", "the url where the component will appear",
         r"alloworigin and product set to", "Which property holds a URL, and which is set to platform?", scope="payout components"),
    Rule("session_policy", "answer_2", "the url where the component will appear",
         r"two (?:distinct )?top.level properties", "Where does policy sit relative to product and allowOrigin? What is nested inside it?"),
    Rule("payout_instruments", "current", "adyen also supports cross-border payouts", "cross.border",
         "Which integration is required? When do local and cross-border payouts need separate instruments on the same bank account?",
         r"(?=.*(?:integration with|adyen for platforms integration|integrat.{0,20}adyen for platforms))(?=.*(?:two|separate).{0,34}instruments)"),
    Rule("bank_limits", "current", "we do not support usd payouts to hong kong users", "cross.border",
         "Check Canadian and Hong Kong users with US bank accounts, arrival uncertainty, fees and consequences for the recipient.",
         r"(?=.*canad)(?=.*hong kong)(?=.*(?:lifting|deduct|fees))(?=.*(?:uncertain|unknown|not guaranteed|unpredictable))"),
    Rule("payout_conflicts", "current answer_1", "czech republic | czk | regular", r"priorit|route",
         "Reconcile Czech wire and Australian instant support against the separate route descriptions and cutoff tables.",
         r"(?=.*czk)(?=.*wire)(?=.*australia)(?=.*instant)", "adyen also supports cross-border payouts"),
    Rule("cutoff_amount", "history", "adyen also supports cross-border payouts",
         r"cut.off and settlement delay depend.{0,78}amount|cutoff and settlement delay depend.{0,78}amount",
         "Are amount limits shown beside the timing table proof that amount changes the delay?",
         r"amount.{0,120}(?:not|neither|no |cannot)|(?:not|neither|no |cannot).{0,110}amount"),
    Rule("third_party_actor", "overview", "send funds to third parties", "third.party transfers require",
         "Is this instruction about business accounts for a user's transfers to third parties?"),
    Rule("retry_trigger", "answer_1", "when you specify multiple priorities", r"priority if necessary",
         "Which unavailable route triggers the next listed priority?"),
    Rule("return_codes", "current", "only retry payouts", "retry",
         "Which return codes permit retry? When must bank details be updated?",
         r"(?=.*recommend)(?=.*(?:bank details|bank account details|1063_101))", "send funds to third parties"),
    Rule("check_window", "history", "status received with reason", r"00:00.03:00 processing window",
         "Does this window bound verification or actual payout processing?", r"(?:verification|checks?).{0,170}(?:process|window)|window.{0,150}(?:checks?|verification)", "send funds to third parties"),
    Rule("tracking_choice", "history", "set up scheduled automatic payouts", r"customer area plus",
         "Can the platform choose Customer Area or webhooks? Which option needs acknowledgement?",
         r"(?:customer area or|alternativ).{0,170}webhook|webhook.{0,115}(?:alternative|or customer area)"),
    Rule("ordered_priorities", "current answer_1 answer_2", "first priority that leads to a valid",
         r"(?:first (?:valid|route)|priorit)", "Which ordered priority is tried at execution? Must every listed route be valid at configuration?",
         r"(?=.*(?:ordered|specified order|in (?:the |its |that )?(?:supplied )?order|listed|list order))(?=.*valid)(?=.*configur)"),
    Rule("scheduled_beneficiary", "answer_1", "set up scheduled automatic payouts", "transfer instrument",
         "Who schedules the payout? Whose verified bank account does the destination instrument represent?",
         r"user.{0,45}verified bank account"),
    Rule("campaign_cause", "current", 'either a specific cause', r"cause and eligible stores per channel",
         "Which selection covers the entire campaign, and which stores vary by channel?"),
    Rule("campaign_immediacy", "current", "updates happen right away for online payments", "online edits apply immediately",
         "Does immediate propagation apply to Customer Area saves or also API edits?",
         r"customer area.{0,40}online edits apply immediately"),
    Rule("campaign_accounts", "history", "enter a comma-separated list of account holder",
         r"account.holder ids and stores per sales channel", "Is account-holder selection campaign-wide or configurable per channel?",
         r"account.holder.{0,120}(?:campaign.wide|whole campaign|campaign level|per channel|once|separate)"),
    Rule("split_modes", "current answer_1", "automatically, using split configuration profiles", "split",
         "Which terminal and Mobile integrations support both automatic store profiles and transaction request splits?",
         r"(?=.*mobile)(?=.*(?:automatic split|automatically))(?=.*(?:either|both (?:split )?methods))",
         "terminal api"),
    Rule("balance_owner", "current answer_1", "any number of balance accounts in your platform",
         r"any number of (?:its |platform )balance accounts", "Does the account belong to the platform or sit on it? Where is the user's share booked?"),
    Rule("surcharge_override", "current answer_1 answer_2", "passing a surcharge amount in the payment request",
         r"(?:payment |dynamic )?request amount (?:overrid|take)", "Is the explicit surcharge amount or the purchase amount overriding configured rules?"),
    Rule("us_debit", "answer_1", "in the us surcharges are not allowed on payments made with a debit card", "us debit payments",
         "Which debit instrument and payment location trigger the US exclusion?"),
    Rule("response_path", "current", "if your user's customer accepts the surcharge", "payment response reports",
         "Which successful response follows acceptance? Distinguish cancellation or failure.",
         r"(?:success|accept).{0,85}payment response reports"),
    Rule("terminal_version", "answer_2", "dynamic surcharge is supported with a terminal api integration",
         r"terminal api software minimum|single.user.account", "Which device runs the minimum software version? Where must the whole surcharge be booked?"),
    Rule("payment_submitter", "history", "calculated surcharge amount from your own system or the third party",
         "third.party service calculates", "Who calculates the amount? Who sends the Terminal API payment request?",
         r"(?:platform|pos app).{0,60}(?:send|submit).{0,50}(?:request|payment)|(?:send|submit).{0,60}platform"),
    Rule("credential_locator", "history", "to configure showing the surcharge confirmation screen",
         r"(?:confirmation screen|roles).{0,55}67.95",
         "Does the older role locator point to the prerequisites table or to confirmation configuration?",
         r"(?:role|credential).{0,120}(?:line|table|prerequisite)|(?:table|line).{0,85}(?:role|credential)"),
    Rule("future_channel", "current", "executiondate.date", r"future execution requires a date",
         "Do the 30-day period, check window and single attempt apply to the API request or to both channels?",
         r"(?:post /transfers|api)[^.]{0,52}future execution requires a date"),
    Rule("payout_capability", "current", "disable payout capabilities", "suspension disables payouts",
         "Which capabilities are disabled, and which linked resources remain active?"),
    Rule("level_by_channel", "change answer_2", "select a capability and, if applicable, its level",
         r"level only if required", "Separate the Customer Area level selection rule from the requestedLevel API instruction.",
         r"if applicable"),
    Rule("liable_holder", "history", "the liable account holder is the account holder", r"distinct from.{0,125}liable account holder",
         "Is the liable holder a type of account holder or an entirely separate kind of object?",
         r"liable account holder.{0,88}(?:an account holder|itself|category|one type|also an)"),
    Rule("manage_role", "current answer_2", "manage account holder capabilities user role",
         r"capabilit.{0,140}(?:level|select)|select.{0,55}capabilit", "Which user role permits capability selection in Customer Area?",
         r"manage account holder capabilities"),
    Rule("deadline_route", "history", "their capabilities and verification deadlines",
         r"customer area and get.{0,155}deadlines", "Does the GET description establish the deadlines displayed in Customer Area?",
         r"deadlines.{0,140}get|get.{0,135}deadline"),
    Rule("compensation", "answer_1", "reserved compensation account", "refunds and chargebacks use",
         "Does this account cover every refund or only the resulting negative balances?"),
    Rule("reserve_funds", "answer_2", "reserve account must have enough funds", r"(?:fails|insufficient).{0,66}still blocks",
         "What balance must be available before blocking collateral and processing the transfer?"),
    Rule("data_retention", "answer_1", "past data is not deleted", "past data remain available",
         "Is earlier data retained, accessible, or both? Which reports remain available?"),
    Rule("terminal_scope", "answer_2", "store-and-forward payments", r"unsent payments are lost|terminal payments and refunds stop",
         "Which unsent payments are lost? Which terminals can no longer initiate new payments or refunds?"),
    Rule("terminal_assignment", "change", "store-and-forward payments", r"loss of unsent payments",
         "Which unsent store-and-forward payments are lost? Where are the unassigned terminals returned?"),
    Rule("edit_defaults", "change", "review the default payment methods", "separate creation step for reviewing",
         "Distinguish reviewing country defaults from optionally editing the payment methods."),
    Rule("instrument_direction", "current", "use this id to create a sweep", "id can target a sweep",
         "Which ID creates a sweep and which object is the target of a manual transfer?"),
    Rule("instrument_rotation", "current", "if you want to rotate payout", "before irreversible deletion",
         "Does this replacement sequence apply to every deletion or only rotating a payout account?",
         r"rotat.{0,150}(?:redirect|replac)"),
    Rule("applied_schedule", "answer_1 answer_2 change", "a payout schedule applied to a balance account",
         r"account de(?:activation|letion)", "Does Remove, DELETE or Deactivate act on the applied payout schedule or the account itself?"),
    Rule("schedule_eligibility", "current answer_1", "balance accounts and transfer instruments must use the same currency",
         "automatic application", "Do both account and instrument match currency and location? Check existing legal entities and the EUR exception.",
         r"(?=.*(?:existing|already).{0,28}legal entit)(?=.*eur)(?=.*(?:location|country))(?=.*transfer instrument[^.]{0,75}currency)"),
    Rule("closing_clock", "answer_2", "salesdayclosingtime of 00:00", r"(?:changes?|amsterdam).{0,65}at 00:00",
         "Does midnight denote the configured closing time or the time of the change?",
         r"salesdayclosingtime (?:of |is )?00:00"),
    Rule("capability_identifier", "history", "capability to send funds to the transfer instrument",
         r"disabled sendtotransferinstrument", "Does the failure table name an API field or just describe a capability?",
         r"sendtotransferinstrument.{0,138}(?:not|without|name|identifier)|(?:not|without|name).{0,110}sendtotransferinstrument"),
    Rule("blocked_object", "history", "payout schedule is disabled", "blocked schedules",
         "Which object did Adyen block? Separate a skipped payout from a disabled schedule.",
         r"(?:blocked|blocking) (?:the )?payout|manuallyskippedbyadyen", earlier="manuallyskippedbyadyen"),
    Rule("nested_split", "history", "set to multi_payin", r"top.level fields include.{0,66}paymentmethod\.type",
         "Is the table using dotted paths or top-level keys? Check type and additionalData against the JSON body.",
         r"(?:nested|inside).{0,160}paymentmethod|paymentmethod.{0,150}(?:nested|inside|under)"),
    Rule("example_environment", "history", "liveendpointurlprefix", "live examples mention",
         "Do the SDK snippets select live or merely comment on liveEndpointUrlPrefix?",
         r"(?=.*(?:test|sandbox))(?=.*comment)"),
    Rule("webhook_sequence", "history", "when the funds are debited from your multi pay-in account",
         "later transaction webhook", "Is this an illustration or a guarantee about delivery order?",
         r"(?:order|sequence).{0,90}(?:guarante|illustrat)|(?:guarante|illustrat).{0,100}(?:order|sequence)"),
)

CAPTIONS = (
    Rule("platform_attribution", "caption", "ios components integration",
         r"(?:guide|documentation).{0,135}(?:flags?|warns?|identifies).{0,38}(?:conflict|mismatch)",
         "Who flags the platform inconsistency, the guide or the wiki comparing the prerequisites and examples?",
         r"(?:wiki|our (?:analysis|review)).{0,175}(?:flag|warn|identif)", "android component"),
    Rule("platform_attribution", "caption", "kotlin",
         r"(?:guide|documentation).{0,135}(?:flags?|warns?|identifies).{0,38}(?:conflict|mismatch)",
         "Who flags the platform inconsistency, the guide or the wiki comparing the prerequisites and examples?",
         r"(?:wiki|our (?:analysis|review)).{0,175}(?:flag|warn|identif)", "ios drop-in"),
    Rule("charge_channel", "caption", "subsequent subscription payments can only be performed",
         r"sessions.{0,145}subsequent", "Which flows support the first payment and which permit subsequent charges?",
         r"subsequent.{0,90}(?:advanced|/payments|only)"),
    Rule("tracking_channel", "caption", "track them by listening to webhooks",
         r"initiat\w* and track\w*.{0,110}(?:transfers api|/transfers)", "Separate initiation channels from ongoing Customer Area or webhook tracking."),
    Rule("tracking_channel", "caption", "using these webhooks, you can track",
         r"initiat\w* and track\w*.{0,110}(?:transfers api|/transfers)", "Separate initiation channels from ongoing Customer Area or webhook tracking."),
)

SHARED = (
    Rule("cryptogram_subject", "merge", "google pay already gives returning shoppers",
         r"it lacks (?:the |a )?.{0,28}cryptogram", "Which request lacks a cryptogram? Name the stored-token payment request explicitly.", scope="api only"),
    Rule("schedule_subject", "merge", "each managed payout schedule has a maximum",
         r"changing (?:an? )?active managed payout schedule", "Which balance-account fields change and which applied schedule constrains them?"),
    Rule("advance_definition", "merge", "do not describe merchant cash advances as financing",
         "capital financing offers", "Date the landing-page description. Which UK advance language and sales-based UI figures replace it?",
         r"landing page.{0,115}(?:captured|september)"),
    Rule("advance_interface", "merge", "daily earnings deduction and the estimated fulfillment period",
         "capital financing offers", "Is the old repayment description safe for the UK advance interface? Check the sales-based figures.",
         r"landing page.{0,115}(?:captured|september)"),
    Rule("selection_examples", "merge", "scenario 3:", "documented priority is", "Check the hierarchy against the funding and rule-selection scenarios on both dates.",
         r"scenario 3.{0,140}scenario 7|conflict", "scenario 7:"),
    Rule("split_precedence", "merge", "rule hierarchy", "transaction.specific split instructions take precedence",
         "Which request overrides the profile for payment, refund, capture or chargeback? Check the capture fallback."),
    Rule("fee_allocation", "merge", "refundcostallocation", r"refunds and chargebacks.{0,160}captured split ratio",
         "Which amount uses the ratio? Which accounts receive fees separately?", r"fees?.{0,85}(?:separate|account)|separate.{0,65}fees?"),
    Rule("mapping_change", "merge", "capitalfundscollection", r"not establish when (?:the )?runtime mapping changed",
         "Does the documentation establish whether a runtime change happened, let alone when?"),
    Rule("round_up", "merge", "round up and one fixed amount", "illustrated round.up screen",
         "Which two-step illustration combines rounding up and one fixed amount? Distinguish rounding alone."),
    Rule("campaign_timing", "merge", "updates happen right away for online payments",
         "campaign edits.{0,30}online changes take effect immediately",
         "Which campaign type, status and Customer Area save does this describe? Does API PATCH have a timing guarantee?"),
    Rule("campaign_timing", "merge", "when the campaign details change or the campaign transitions",
         "campaign edits.{0,30}online changes take effect immediately",
         "Which campaign type, status and Customer Area save does this describe? Does API PATCH have a timing guarantee?"),
    Rule("allocation_request", "merge", "in your payment request, you specify the split instructions",
         r"\ba request without split instructions books", "Does this apply to payment allocation, refund or both?"),
    Rule("refund_actor", "merge", "this refund split logic is in pilot phase",
         r"(?:in|within) the pilot.{0,28}check the store", "Which refund logic pilot applies? Who checks the profile and applies the fallback?"),
)

def locate(text, anchor):
    position = text.find(anchor)
    return text.count("\n", 0, position) + 1 if position >= 0 else None


def finding(rule, text, field, location, correction=""):
    match = re.search(rule.claim, text)
    if not match:
        return
    if rule.qualified and re.search(rule.qualified, correction if field == "history" else text):
        return
    return dict(rule=rule.name, field=field, question=rule.question, **location,
                text=text[max(0, match.start() - 55):match.end() + 115])


class ClaimChecks:
    """Bind review questions to the current pair once. Never consult a review outcome."""
    def __init__(self, active, prior):
        # Both inputs are the existing line-preserving normalized bodies.
        self.rules = []
        for rule in SOURCE + CAPTIONS + SHARED:
            if rule.scope and rule.scope not in active:
                continue
            new = locate(active, rule.anchor)
            if not new:
                continue
            old = locate(prior, rule.earlier or rule.anchor)
            if rule.earlier and not old:
                continue
            self.rules.append((rule, dict(current_line=new, previous_line=old)))
        self.has_previous = bool(prior)

    def hints(self, retained):
        """Take the pre-round chapter, never a later draft or a reviewer note."""
        history = plain(retained)
        for rule, loc in self.rules:
            if rule.fields == "caption" or (
                "history" in rule.fields.split() and loc["previous_line"]
                and re.search(rule.claim, history)
            ):
                yield "claim_" + rule.name, dict(question=rule.question, **loc)

    def inspect(self, fields):
        for rule, loc in self.rules:
            for field in rule.fields.split():
                if field == "merge" or (field == "answer_2" and not self.has_previous):
                    continue
                if field == "history" and not loc["previous_line"]:
                    continue
                if hit := finding(rule, fields[field], field, loc, fields["change"]):
                    yield hit


def shared_claims(evidence, diff, prose):
    """Use the row's own evidence. Keep linked guidance separate from other claims."""
    owners = {}
    for slug, ev in evidence.items():
        if ev.claims is None:
            continue
        for rule, loc in ev.claims.rules:
            if rule.fields == "merge":
                owners.setdefault(rule, []).append(dict(contributor=slug, **loc))
    for n, row in enumerate(diff.splitlines(), 1):
        m = re.match(r"^\+[-*+] +\[\[([^]|#]+)(?:[|#][^]]*)?\]\]\s*(.+)$", row)
        if not m:
            continue
        slug = m[1].rsplit("/", 1)[-1].removesuffix(".md")
        if slug not in evidence or evidence[slug].claims is None:
            continue
        for rule, loc in evidence[slug].claims.rules:
            if rule.fields == "caption":
                if hit := finding(rule, plain(m[2]), f"diff:{n}", {}):
                    yield dict(hit, evidence=[[dict(contributor=slug, **loc)]])
    # The hierarchy warning can be a separate paragraph under the same section.
    # Require both conflicting scenarios, not just a generic conflict callout.
    hierarchy = any("rule hierarchy" in line and "scenario 3" in line and "scenario 7" in line
                    and "funding" in line and "currency" in line and re.search("uncertain|disagree|conflict", line)
                    for _, line in prose)
    grouped = {}
    for field, text in prose:
        for rule, sources in owners.items():
            if rule.name == "selection_examples" and hierarchy:
                continue
            if hit := finding(rule, text, field, {}):
                key = field, rule.name
                item = grouped.setdefault(key, dict(hit, evidence=[]))
                item["evidence"].append(sources)
    yield from grouped.values()

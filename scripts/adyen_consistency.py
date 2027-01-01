"""Advisory Adyen checks for independently readable answers and dated history.

Rules bind to phrases from one capture pair, never to campaign identifiers,
review decisions or later drafts. See adyen_refresh for invocation.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

if __package__:
    from .adyen_ingest_checks import plain
else:
    from adyen_ingest_checks import plain


@dataclass(frozen=True)
class Check:
    name: str
    anchor: str
    fields: str
    claim: str
    question: str
    qualifier: str = ""
    scope: str = ""  # additional evidence required on the same guide


# A qualifier in another answer never clears a warning. Historical checks
# also allow an explicit qualification in the dated comparison.
SOURCE_CHECKS = (
    Check("minor_contact", "onboard minor users", "history", r"(?:minor|under.13).{0,115}(?:adyen contact|contact(?:ing)? adyen)",
          "Which API version is required for minors, and what is the purpose of contacting Adyen?", r"(?:information|not a prerequisite|enquir|guidance).{0,65}contact|contact.{0,90}(?:information|not a prerequisite|guidance)"),
    Check("control_location", "ubos through control", "history", r"\bus organi[sz]ations?\b",
          "Does the US control rule turn on where the organization operates?", r"operat.{0,24}(?:united states|us\b)"),
    Check("fund_recipient", "balance account: holds", "answer_1", r"(?:receiv\w* )?(?:fund )?transfers? (?:or|and) payouts? to",
          "Where do incoming transfers land, and which instrument receives a payout?"),
    Check("support_trigger", "suspicious activity", "current", r"(?:support channel|support line|credential loss|potential fraud)",
          "Is suspicious activity independently reportable even without confirmed illegality?", "suspicious", "complaintreports@"),
    Check("annual_judgment", "patterns of vulnerability", "current", r"(?:pattern|vulnerabilit).{0,100}annual|annual.{0,100}pattern",
          "Whose judgment determines which patterns might require Adyen's attention?", r"believ|judg|considers?|thinks?|opinion"),
    Check("template_identity", "template must be sent", "answer_2", r"(?:same|unchanged|identical) (?:quarterly )?template",
          "Do the sources confirm the file contents or just the duty to use the provided template?", r"(?:cannot|unknown|does not|unverified).{0,60}(?:template|file|content)"),
    Check("capital_request", "request capital", "answer_1", r"offer",
          "Must the marketplace explain the user request prerequisite before any offer?", r"(?:tell|explain|inform|communicat|disclose).{0,76}(?:must|required|need to) request|request.{0,35}(?:required|prerequisite)", "capital offer"),
    Check("advance_material", "approve your customer-facing materials", "current", r"approval|approve",
          "Distinguish component control, prelaunch customer-facing material approval and later material changes.", r"material changes"),
    Check("advance_fee", "extra fee", "answer_1", r"fees?|charg\w+",
          "Which additional fees to users are prohibited for advances? Are both direct and indirect charges covered?", r"(?:additional|extra).{0,48}indirect|indirect.{0,48}(?:extra|additional)", "merchant cash advance"),
    Check("advance_acceptance", "consumer credit protections", "answer_1", r"(?:accept|acknowledg|confirm)",
          "What does terms acceptance acknowledge about credit, loans and consumer protections?", r"consumer credit|credit protection", "merchant cash advance"),
    Check("consent_prompt", "consent with a tick box", "answer_1 change", r"(?:obtain|require|record).{0,58}tick.box consent",
          "Does the Ireland interface need to prompt for consent or guarantee receipt of consent?", r"prompt|ask (?:the )?user"),
    Check("cdn_integrity", "use the integrity attribute", "history", r"(?:optional sri|sri.{0,16}optional)",
          "What is required when embedding the CDN script and stylesheet?", r"(?:integrity|sri).{0,70}(?:instruct|require|both|not optional)|(?:instruct|require|both).{0,72}(?:integrity|sri)"),
    Check("split_account", "balance account does not exist", "answer_1", r"(?:missing|omitted) (?:balance )?account",
          "Is the specified account nonexistent, or did the request omit an account?"),
    Check("liable_direction", "liable balance account", "answer_2", r"refund (?:goes|is returned|is sent) to (?:the )?(?:marketplace's )?liable",
          "Does the liable balance account bear the refund or receive the funds?"),
    Check("commission_account", "commission: deducts", "current", r"(?:split|refund)",
          "Compare required account per split with the Commission example. Can runtime acceptance be inferred?", r"commission.{0,155}(?:omit|miss|account|example)|account.{0,160}commission", "refund without split instructions"),
    Check("transfer_remedy", "internal transfer", "history", r"(?:require|must).{0,28}internal transfer",
          "Is an internal transfer the sole remedy for incorrect bookings?", r"internal transfer.{0,90}(?:option|available|only|possible)|(?:can|may|option).{0,40}internal transfer"),
    Check("originator_choice", "doing business as name", "current", r"originator",
          "What can the marketplace do if it elects to change its originator name?", r"if.{0,60}(?:change|choose|want|modify)|(?:can|may|option).{0,65}(?:doing business|dba|originator)"),
    Check("no_action_scope", "no action object", "change", r"(?:without an action|no action).{0,45}exempt",
          "Which Web and mobile flows document this interpretation? Check Flutter and React Native separately.", r"flutter.{0,60}(?:react native|exempt)|react native.{0,40}flutter", "flutter drop-in"),
    Check("ip_scheme", "required for visa and jcb transactions", "answer_1", r"shopperip",
          "Which schemes require the shopper IP on Web and mobile redirect fallback?", r"(?:visa.{0,15}jcb|jcb.{0,15}visa)[^.]{0,42}shopperip|shopperip[^.]{0,70}(?:visa.{0,15}jcb|jcb.{0,15}visa)", "native 3d secure 2"),
    Check("ios_sdk_version", "get the sdk version", "current answer_1", r"\bios\b",
          "What SDK version must the iOS payment request provide?", r"sdk.?version|version of (?:the )?(?:current )?sdk", "native 3d secure 2"),
    Check("flutter_channel", "flutter drop-in", "current", r"flutter",
          "Check the Android channel against the Flutter iOS return description and the Android Components return URL exception.", r"flutter.{0,155}(?:channel|returnurl)|channel.{0,90}flutter", "get the sdk version"),
    Check("action_storage", "store the action.paymentdata", "answer_1", r"android drop.in (?:itself )?(?:stores?|saves?)",
          "Who stores action.paymentData for the earlier Android API, where and for which actions?"),
    Check("test_methods", "add the cards that you want to accept", "answer_2 change", r"(?:requir|setup|set.up|backend|prerequisit).{0,78}test cards?\b",
          "Distinguish enabling accepted card methods in the test Customer Area from using test card numbers.", scope="redirect 3d secure"),
    Check("manual_capture_duty", "also need to capture the payment", "history", r"may (?:still )?require capture.{0,50}manual",
          "When manual capture is configured, is capture optional after Authorised?", r"(?:earlier|historic|previous).{0,100}manual capture|manual capture.{0,135}(?:earlier|historic|mislead|too weak|understat)"),
    Check("redirect_encoding", "url-encoded redirectresult", "answer_2", r"get.{0,35}decoded redirectresult|decoded redirectresult.{0,60}get",
          "What is URL-encoded on return and who decodes and submits it?", r"url.encoded|url.decode"),
    Check("redirect_legs", "handleaction", "history", r"redirects?.{0,40}issuer and (?:then )?back",
          "Who handles the outbound redirect and what brings the shopper back?", r"(?:histor|earlier|prior|component).{0,90}(?:return leg|both (?:redirect )?legs|outbound|issuer redirects|redirects back)"),
    Check("holder_collection", "configure drop-in to collect the card holder name", "current answer_1", r"drop.in|holdername",
          "Separate configuring name collection from when name entry is mandatory.", r"configur.{0,76}(?:holder.?name|name collection)|(?:holder.?name|name collection).{0,52}configur", "existing web drop-in integration"),
    Check("acquirer_match", "acquirer data mismatches", "current", r"psp|authori[sz]",
          "Which enrollment data should match across authentication and authorization, and what happens if it differs?", r"acquirer.{0,100}(?:match|refus)|match.{0,50}acquirer"),
    Check("cryptogram_examples", "mpidata.cavv", "current", r"authori[sz]",
          "Do the SDK examples omit a cryptogram required by the mapping table?", "cavv", "acquirer data mismatches"),
    Check("async_outcome", "asynchronous adjustment", "current", r"confirm final authori[sz]ation through webhooks",
          "Which adjustment is asynchronous and which response confirms the final amount?"),
    Check("capture_setting", "additionaldata.manualcapture", "change", r"(?:per.request|flag).{0,65}\b(?:allows?|enables?)\b.{0,30}account.wide",
          "Can a request-level capture flag configure the whole account?"),
    Check("partial_exception", "multiple partial captures", "current", r"adjustment after (?:the )?first partial",
          "How does the multiple-capture exception relate to the amountUpdates endpoint restriction?", r"uncaptured|not yet captured|overlap|endpoint.{0,45}restrict", "adjustauthorisationdata"),
    Check("extension_schemes", "extend the authorization", "current", r"exten(?:d|sion)",
          "Check scheme-specific validity, asynchronous extensions, refusal and webhook monitoring.", r"visa.{0,35}discover|discover.{0,35}visa", "second risk assessment"),
    Check("increase_result", "second risk assessment", "current", r"klarna",
          "What happens on a Klarna increase, rejection and reorder? What happens to the original authorization?", r"risk (?:check|assessment)|credit (?:check|lookup)"),
    Check("payment_switch", "different payment method", "current", r"final capture",
          "What if the customer switches methods before capture?", r"switch|different payment method|changes? (?:the )?payment method", "adjustauthorisationdata"),
    Check("handler_scope", "actions.reject()", "current answer_1", r"resolve successful",
          "Which Web handlers must resolve and reject, and for which API outcomes?", r"onsubmit.{0,84}onadditionaldetails|onadditionaldetails.{0,84}onsubmit"),
    Check("web_redirect_owner", "redirectresult", "answer_1", r"drop.in (?:passes|sends|submits|retrieves) redirectresult",
          "Which step belongs to Drop-in, the merchant website and its server?"),
    Check("ios_example_scope", "ios api only", "answer_2", r"\bios curl examples? (?:changed|switched)",
          "Separate iOS Drop-in and Components examples from the API-only channel.", r"api.only.{0,90}(?:already|retained|unchanged)"),
    Check("network_failure", "network_error:", "answer_1", r"network_error",
          "Is a timeout an example? Which SDK server call failed, and where is the error reported?", r"onerror.{0,156}(?:failed|failure)|(?:failed|failure).{0,156}onerror", "drop-in"),
    Check("session_handoff", "full response from the /sessions", "current", r"sessiondata",
          "Check the full session response and the version-specific React Native Drop-in instructions.", r"full (?:/sessions |session )?response|entire (?:/sessions |session )?response"),
    Check("manual_stage", "separate capture", "current", r"after manual authori[sz]ation",
          "Does manual refer to the capture setting or the authorization?"),
    Check("domestic_business", "us domestic", "caption", r"eligible us domestic transactions",
          "What business eligibility applies as well as the transaction geography?", scope="enhanced scheme"),
    Check("sender_permission", "top-up", "current", r"\bomit (?:either|both|the) nested",
          "Which sender fields may be omitted when the corresponding top-level object is supplied?"),
    Check("placeholder_name", "common placeholder", "answer_1", r"placeholder names? (?:and|are|is)",
          "Does this restriction refer to common placeholder names?", r"common placeholder"),
    Check("validation_retry", "refund_with_data", "current", r"(?:correct|fix).{0,25}resubmit",
          "Which validation events and success value allow resubmission? Check later rejection separately.", r"success.{0,10}false"),
    Check("refund_test", "refund failed", "answer_1", r"holdername",
          "After making the test card payment, which operation triggers the failed refund webhook?", r"(?:then |and |must )refund (?:it|the|that|this)|refund (?:that |the )?(?:card )?(?:payment|transaction)|submit.{0,12}refund"),
    Check("grabpay_reference", "grabpay", "history", r"optional (?:reason/)?reference",
          "Is the historical reference optional for GrabPay?", r"(?:optional|summary|exception).{0,85}grabpay.{0,60}requir|grabpay.{0,55}requir.{0,85}(?:optional|exception)"),
    Check("amount_endpoint", "amountupdates", "answer_1", r"adjustauthorisationdata",
          "Which endpoint updates a payment amount, as distinct from updating a session?", r"/amountupdates", "patch /sessions"),
    Check("disable_all", "batchdelete", "answer_1", r"migrat.{0,48}/disable",
          "Which legacy callers intend to remove every token for one shopper?", r"/disable.{0,90}(?:all|every)|(?:all|every).{0,42}/disable"),
    Check("store_filter", "filtering", "answer_2", r"filtering as (?:dependent|requir)",
          "Does the prior release describe a configured case or a general prerequisite?", scope="store"),
    Check("esd_exceptions", "enhancedschemedata", "change", r"move enhanced scheme data",
          "Which operations are excluded from the migration away from additionalData?", r"amountupdates|amount updates|excludes? enhancedschemedata", "batchdelete"),
    Check("surcharge_exclusions", "surcharges are not allowed", "current", r"united states",
          "Which consumer and debit cards are excluded despite the region listing?", r"eea.{0,110}debit|debit.{0,110}eea", "carddetails"),
    Check("surcharge_request", "pass the full amount that includes the surcharge", "current", r"(?:^|\. )capture or refund (?:the )?full amount",
          "Does the full-amount instruction apply when making a capture or refund request?", scope="carddetails"),
    Check("surcharge_definition", "make a one-click payment", "concept", r"pilot for api.only.{0,50}raw or encrypted",
          "Does the retained definition exclude stored-card one-click payments? Submit a separate concept repair.", scope="skipcvcforoneclick"),
    Check("absent_token", "shopper is not present", "answer_1", r"must (?:also )?call /payments when the shopper is absent",
          "Is this instruction limited to token payments?", scope="sessions"),
    Check("sample_success", "example response for a subscription payment", "answer_1", r"(?:example|sample).{0,65}(?:proves?|means?) no (?:actual|real)",
          "Does a sample result establish either success or failure of an actual charge?"),
    Check("no_return", "return to your website or app", "history", r"(?:does not|doesn't|fails? to) return.{0,38}(?:resolved|confirmed|determined).{0,24}webhook",
          "What has to finish before the webhook can resolve a missing return?", r"(?:no.return|non.return).{0,75}(?:complet|only)|complet.{0,94}(?:does not|doesn't|fails? to) return"),
    Check("token_requests", "recurringprocessingmodel", "answer_2", r"for token creation and subsequent token payments",
          "Which *payment requests* create or use a token? Is there a separate creation route?", scope="classic"),
    Check("risk_cookie", "_rp_uid", "current", r"optional (?:cookie )?_rp_uid|_rp_uid (?:cookie )?is optional",
          "Distinguish whether the SDK sets the cookie from whether risk management needs it."),
    Check("iframe_origin", "iframe", "answer_1", r"cross.domain redirects? fail",
          "Which two origins differ when a checkout iframe breaks redirects?"),
    Check("ach_start", "ach direct debit", "answer_1", r"existing ach direct debit web components?",
          "Is the existing integration for Web Components generally or already specific to ACH?"),
    Check("method_credential", "payment methods read and write", "current", r"management api",
          "Which role belongs on the API credential? Check store identifiers separately from user permissions.", r"credential.{0,90}read and write|read and write.{0,85}credential"),
    Check("bundled_brands", "diners club", "answer_1", r"where discover and diners",
          "Can Discover and Diners Club ever be activated independently under this rule?"),
    Check("support_authority", "supportemail", "answer_1", r"only (?:adyen )?support can",
          "Which change is unavailable to merchants and whom should they contact? Is exclusivity established?"),
    Check("token_region", "new zealand", "caption", r"(?:checkout|capture).{0,48}and tokenization for.{0,42}only",
          "Do these regions constrain recurring tokenization or also initial payments?", scope="afterpay"),
    Check("cancel_or_refund", "you want to return the funds to the shopper", "current", r"(?:^|\. )cancel before capture or refund",
          "Is cancellation permitted before capture? When is the refund needed to return funds?", scope="first installment"),
    Check("installment_object", "first installment", "history", r"cancel\w* and refund\w* the first install?ment",
          "Which object gets canceled and which amount is returned to whom?", r"(?:earlier|previous|historical|mislead).{0,305}cancel\w* the payment|cancel\w* the payment.{0,90}(?:earlier|historical|previous)"),
    Check("verification_actor", "handles the outcome that you selected", "answer_2", r"(?:integration|server) calls /payments/details and checks",
          "Who sends the API request and who verifies the selected test result?"),
    Check("item_condition", "items that the shopper intends to purchase", "answer_2", r"optional item information",
          "Does the guide say to include item information when applicable?"),
    Check("beneficiary_identity", "beneficiaryid", "current answer_1", r"beneficiaryid",
          "Whose ANCV ID is collected at checkout, and which two formats does it take?", r"(?:ancv id|beneficiaryid).{0,100}(?:at checkout|collected|collect |entered|provid)|(?:at checkout|collect|entered|provid).{0,100}(?:ancv id|beneficiaryid)"),
    Check("sample_amounts", "beneficiaryid", "history", r"mixes amounts|3000.{0,19}2500.{0,19}2400",
          "Do amounts in different ANCV examples belong to the same details response?", r"(?:earlier|histor|different|separate).{0,165}(?:3000|2400|2500)|3000.{0,80}(?:different|separate|later)"),
    Check("partial_webhook", "partial payment", "answer_2", r"without separate reversal webhooks",
          "Which cancellations or refunds lack a separate webhook per partial payment?", scope="ancv"),
    Check("cancel_actor", "ancv", "answer_1 answer_2", r"cancellation in drop.in",
          "Who cancels the ANCV payment, and who then cancels the order?", r"shopper cancels?[^.]{0,90}drop.in (?:then )?cancels"),
    Check("wallet_fields", "apple pay", "change answer_2", r"absence of additional apple pay",
          "Which API calls need no extra parameters? Distinguish that from absence of additional fields."),
    Check("wallet_callback", "onvalidatemerchant", "history", r"server.{0,110}(?:resolves?|rejects?) the callback",
          "Who requests a merchant session and who resolves or rejects the client callback?", r"client.{0,90}resolv|resolv.{0,60}client|merchant.{0,58}callback.{0,65}server"),
    Check("wallet_token", "cryptogram", "answer_1", r"the token request lacks",
          "Which returning shopper, wallet and one-click token reuse path lacks this cryptogram?"),
    Check("shipping_accept", "shipping", "current answer_1", r"address (?:and method )?changes",
          "Separate accepted addresses, which trigger recalculation, from rejected ones.", r"accepted address|if (?:the |an )?(?:shipping )?address is (?:valid|accepted)|accepting (?:the )?address", "apple pay"),
    Check("address_condition", "deliveryaddress", "current", r"deliveryaddress can be omitted when both addresses match",
          "Which exact request fields are compared, and who may omit the delivery field?"),
    Check("redirect_type", "redirectshopper", "answer_1", r"redirectshopper action",
          "Distinguish resultCode from the action's type."),
    Check("test_continuity", "kcp", "answer_2", r"(?:direct )?testing remains unavailable",
          "Which testing limit was actually established on each date?"),
    Check("bank_processing", "sent to the bank for processing", "current", r"bank processing (?:has )?(?:begun|started)",
          "Does the status show submission to the bank or actual bank processing?"),
    Check("stored_array", "storedpaymentmethods", "answer_1", r"only saved methods yield",
          "Is the response when no saved methods exist specified?"),
    Check("blik_discovery", "blik with code", "current", r"(?:discover|/paymentmethods).{0,85}minor.unit",
          "Which BLIK discovery branch specifies the amount in minor units?", r"(?:with (?:the )?code|code.based|for code payments).{0,70}(?:minor.unit|amount.value)|(?:minor.unit|amount.value).{0,45}(?:with code|code branch)"),
    Check("example_types", "storepaymentmethod", "answer_2", r"(?:still|continue to) differ.{0,38}storepaymentmethod",
          "Did the prior capture contain two examples with differing value types?", scope="blik"),
    Check("issuer_agreement", "legal agreement directly", "current", r"mexic",
          "What fee applies in Mexico and which unlisted issuers require a direct agreement?", r"(?:agreement|contract).{0,150}(?:additional|extra) (?:installment )?fee|(?:additional|extra) (?:installment )?fee.{0,150}agreement"),
    Check("plan_count", "installments.plan", "answer_1", r"installments.plan with value \d",
          "Separate the Japanese plan string from the numeric installment count."),
    Check("mexico_parties", "additional fee by card schemes", "answer_1", r"mexico (?:pays|settles|charges)",
          "Name the receiving merchant, charging scheme and issuing bank for out-of-list agreements."),
    Check("esd_endpoint_order", "enhancedschemedata", "change", r"/sessions (?:or|and) /payments respectively",
          "Do the endpoint pairs in the comparison follow the order of the integration flows?"),
    Check("ineligible_business", "business is", "current answer_2", r"(?:without|ignore\w*|drop\w*) (?:the )?ineligible.{0,36}esd",
          "What happens when the business is ineligible even if the ESD is valid? Check all excluded MCCs.", scope="enhancedschemedata"),
    Check("field_retirement", "passengername", "change", r"when (?:earlier|older|old).{0,18}fields (?:ceased|stopped)",
          "Does either dated example establish that legacy fields stopped working at all?", r"whether.{0,48}when"),
    Check("airline_choice", "passengername", "answer_1", r"(?:instructs?|directs?|requires?) merchants.{0,90}to send",
          "Is airline data optional for eligible merchants? Which object is required if sent?", scope="airline"),
    Check("passenger_format", "last name + first name or initials", "current", r"airline",
          "Check passenger name order and title against the payment and capture examples.", r"last name (?:first|then|followed)|surname"),
    Check("capture_data_scope", "enhanced scheme data", "answer_2", r"excluded checkout capture(?:\b|s)",
          "Does the historical restriction concern all capture or sending this ESD in a Checkout capture? What did Classic support?"),
    Check("shipping_level", "shipfrom", "current answer_2", r"(?:destination and ship.from|shipping fields)",
          "Which data level requires shipping fields, and which three conditions must all hold?", r"level 3 (?:requires? )?(?:destination|shipping|ship.from)|(?:destination|shipping fields|ship.from).{0,62}(?:level 3|l3)"),
    Check("optional_fields", "drop the optional fields", "answer_1", r"drop\w* (?:only )?(?:malformed|incorrectly formatted) optional",
          "When one optional field fails formatting, which fields are actually submitted?"),
    Check("esd_prerequisites", "lodging", "change", r"general esd prerequisites.{0,21}unchanged",
          "Which eligibility constraints stayed the same, and which prerequisites changed?"),
    Check("shopper_choice", "storepaymentmethod", "answer_2", r"only (?:the )?(?:documented )?shopper selection",
          "Does a documented trigger establish exclusive behavior when the shopper does not opt in?"),
    Check("version_variation", "components v5", "current", r"options vary by version",
          "Compare the actual option names and defaults across the two SDK tables."),
    Check("submerchant_reuse", "populates sub-merchant details", "current change answer_2", r"(?:reuse|reuses) (?:of )?(?:initial )?payment details",
          "Which subset of the initial payment data is automatically populated for later modifications?"),
    Check("mcc_transaction", "sub-merchant", "answer_2", r"every post /payments transaction",
          "Which card transactions and facilitator integration require both MCC fields?"),
    Check("legacy_checkbox", "enablestoredetails", "history", r"instead uses the enablestoredetails checkbox",
          "Does the older checkbox replace the Sessions request and token-created event?", r"checkbox.{0,85}(?:replace|substitut|session request)|(?:earlier summary|historical).{0,65}checkbox"),
    Check("selection_inference", "storepaymentmethod", "answer_1", r"independently of.{0,25}checkbox",
          "Does the guide establish webhook behavior independently of the shopper's choice?"),
    Check("effective_date", "supportemail", "change", r"(?:added|introduced) a requirement",
          "Is the requirement newly documented, or is its introduction date established?"),
    Check("address_exclusions", "supportemail", "current", r"supportemail",
          "Are placeholder, no-reply, internal and personal addresses excluded? Who must request a change?", r"placeholder.{0,95}(?:personal|internal)|(?:internal|personal).{0,90}placeholder"),
)

# Inspect both the proposed prose and unchanged definitions. A rule only
# applies when the same contributor supplies its evidence and scope.
MERGE_CHECKS = (
    Check("version_heading", "android drop-in v4", "merge", r"drop.in v4 prerequisite",
          "Is v4 a section label or an actual prerequisite? Check the card entry alternatives."),
    Check("browser_scope", "browserinfo", "merge", r"(?:web|redirect).{0,103}validat\w*.{0,23}browserinfo",
          "Check the Advanced Web payment scope, failure consequence and standalone exception.", r"advanced web.{0,75}components.{0,260}prevents"),
    Check("adjustment_confirmation", "synchronous adjustment", "merge", r"check the asynchronous webhook outcome",
          "Which adjustment needs webhook confirmation? How do synchronous adjustment and final capture differ?"),
    Check("issuer_extension", "extend the authorization", "merge", r"extension uses.{0,95}issuer.dependent",
          "Which schemes support extension, which cannot extend, and what follows an issuer refusal?"),
    Check("ach_message_type", "disclaimermessage", "merge", r"(?:ach|mandate|nacha).{0,425}disclaimermessage|disclaimermessage.{0,400}(?:nacha|ach direct debit|authori[sz]ation)",
          "Distinguish the object from its string property, check matched link values, and separate notice from authorization.",
          r"disclaimermessage.message.{0,320}(?:nacha|authori[sz]ation)", "ach direct debit"),
    Check("refund_default", "refund without split instructions", "merge", r"full refund.{0,100}authorization split",
          "Did the previous rule require a refund equal to the original payment? What if authorization had no splits?"),
    Check("refund_pilot", "refund without split instructions", "merge", r"(?:in the pilot|without it).{0,105}use the capture ratio",
          "Who applies the no-split defaults and when does one full capture qualify?"),
    Check("partner_system", "pay-in partner", "merge", r"agree on repayment",
          "What process must exist in the partner system first, and who repays the customer?"),
    Check("payout_api", "executiondate", "merge", r"executiondate.date",
          "Does this limit govern future API requests, the Customer Area, or both?", r"transfers api|post /transfers"),
    Check("report_availability", "hourly", "merge", r"(?:files|reports) (?:arrive|delivered)",
          "Does the guide specify availability of data or delivery of a report?", scope="payout report"),
    Check("surcharge_display", "carddetails", "merge", r"server.{0,127}discloses the surcharge",
          "Which system calculates the surcharge and which displays it before the shopper proceeds?"),
    Check("recurring_actor", "one-click", "merge", r"all recurring payment systems|recurring payments are merchant.initiated",
          "Does Adyen also include shopper-initiated one-click payments in this category?", scope="tokenize"),
    Check("raw_card_storage", "raw card", "merge", r"never (?:store )?the raw card",
          "Scope storage to the token flow and check the guide's full PCI compliance condition."),
)

LINK = re.compile(r"\]\([^)\n]*\)")
RANGE = re.compile(r"\b(\d+)(?:[-–](\d+))?\b")
LOCATORS = (
    Check("return_protocol", "flutter api only", "change", r"flutter api.only.{0,100}https.{0,18}return.?url",
          "Does the earlier cited passage actually state the HTTP or HTTPS return URL requirement?"),
    Check("partial_manual", "to partially capture a payment", "answer_1", r"partial capture requires manual capture",
          "Does the local citation include the manual capture prerequisite, or only implementation examples?"),
)


def normalize(line):
    return plain(LINK.sub("", line).replace("[", "").replace("\\_", "_"))


def body(lines):
    # Ignore collector metadata and preserve original evidence line numbers.
    start = 0
    for i, line in enumerate(lines):
        if line.strip() and not line.startswith("<!--"):
            if line == "---" and "---" in lines[i+1:]:
                start = lines.index("---", i+1) + 1
            break
    return "\n" * start + "\n".join(map(normalize, lines[start:]))


def protocol_line(lines):
    """Find the field specification in the Flutter API-only tab, skipping samples."""
    active = False
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            heading = normalize(line[3:])
            if heading == "flutter api only":
                active = True
            elif active and re.search(r"api.only|drop.in|components", heading):
                break
        elif active:
            text = normalize(line)
            if all(t in text for t in ("returnurl", "include the protocol", "http://", "https://")):
                return n
    return None


def positions(text, phrases):
    return {p: text.count("\n", 0, n) + 1 for p in phrases if (n := text.find(p)) >= 0}


def contains(lines, spans, terms):
    for a, b in spans:
        if 1 <= a <= b <= len(lines):
            passage = normalize(" ".join(lines[a-1:b]))
            if all(t in passage for t in terms):
                return True
    return False


class Consistency:
    """Index once. Keep only relevant questions and unmodified line numbers."""
    def __init__(self, current, previous, *, normalized=None):
        text, old = normalized if normalized is not None else (body(current), body(previous))
        checks = [g for g in SOURCE_CHECKS + MERGE_CHECKS + LOCATORS
                  if (not g.scope or g.scope in text) and g.anchor in text]
        anchors = {g.anchor for g in checks}
        now, then = positions(text, anchors), positions(old, anchors)
        self.bound = {}
        for g in checks:
            if (g.fields == "history" and (g.anchor not in then or (g.scope and g.scope not in old))) or (g.fields == "answer_2" and not old):
                continue
            if g.name == "return_protocol":
                a, b = protocol_line(current), protocol_line(previous)
                if not (a and b):
                    continue
            else:
                a, b = now[g.anchor], then.get(g.anchor)
            self.bound[g.name] = (g, dict(current_line=a, previous_line=b))

    def hints(self):
        # Limit extra pre-draft cues to carried history and rules with a
        # second scope signal. Inspect the full set on actual claims.
        return {k: dict(question=g.question, **loc) for k, (g, loc) in self.bound.items()
                if g.fields == "history" or (g.scope and g.fields != "merge")}

    def inspect(self, fields, ev):
        for g, loc in self.bound.values():
            if g.fields == "merge":
                continue
            for key in g.fields.split():
                if key in ("history", "answer_2") and not ev.previous_lines:
                    continue
                text = fields[key]
                match = re.search(g.claim, text)
                if not match:
                    continue
                # A retained misstatement can also be explicitly corrected in
                # the dated warning. Do not borrow from other reader surfaces.
                if g.qualifier and (re.search(g.qualifier, text)
                        or (key == "history" and re.search(g.qualifier, fields["change"]))):
                    continue
                if g.name == "return_protocol":
                    if not all(ev.dates):
                        continue
                    segment = text[match.end():].split(")", 1)[0]
                    groups = dict(re.findall(r"(\d{4}-\d\d-\d\d)\s+(?:lines? )?([\d ,–-]+)", segment))
                    sides = zip(ev.dates, ("current_line", "previous_line"), (ev.lines, ev.previous_lines))
                    if all(any(1 <= a <= loc[field] <= b <= len(lines)
                               for a, b in ranges(groups.get(date[1], "")))
                           for date, field, lines in sides):
                        continue
                if g.name == "partial_manual":
                    # Use the following citation of this claim, not the one
                    # governing the preceding test deadline.
                    cited = re.search(r"\blines? ([\d ,–-]+)", text[match.end():])
                    if cited and contains(ev.lines, ranges(cited[1]), ("partially capture", "manual capture")):
                        continue
                yield dict(rule=g.name, field=key, question=g.question, **loc,
                           text=text[max(0, match.start()-55):match.end()+102])


def ranges(cited):
    return [(int(a), int(b or a)) for a, b in RANGE.findall(cited)]


def merge_consistency(evidence, prose):
    """Preserve individual paragraph scope and supplying guide identities."""
    grouped = {}
    for slug, ev in evidence.items():
        if ev.consistency is None:
            continue
        for g, loc in ev.consistency.bound.values():
            if g.fields == "merge":
                grouped.setdefault(g, []).append(dict(contributor=slug, **loc))
    for rule, locators in grouped.items():
        for field, text in prose:
            match = re.search(rule.claim, text)
            if match and not (rule.qualifier and re.search(rule.qualifier, text)):
                yield dict(rule=rule.name, field=field, question=rule.question, evidence=[locators],
                           text=text[max(0, match.start()-56):match.end()+112])

# P03 retrieval audit

Each of 28 independent sessions received the three installed guides in one payment family, their verified routes and complete primary captures. The seven July comparisons stayed separate. Each guide had two questions fixed in the manifest before classification. The reviewers supplied answers and graded the retrieval evidence. This tests assisted retrieval on the assigned guide. It does not establish unaided search accuracy or current product availability.

Start at the [root index](../../../../wiki/index.md), continue through [PayPal](../../../../wiki/paypal-index.md) and follow the [APM topic](../../../../wiki/concepts/paypal-apm.md) or a source link to the dated capture.

## Positions 1–3

[Evidence and questions](queries/q01-03/fd362610d478/input.json) · [Reviewer answers](queries/q01-03/fd362610d478/answer.json)

### 1. PayPal developer portal · BLIK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-blik.md) · [December evidence](../../../../raw/paypal-new/blik-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 34, 38, 42, 50, 51, 52, 56, 57, 61, 62

[July comparison](../../../../raw/paypal-new/blik-2026-07-15.md) · same URL

**PASS**  Which December 26, 2026 PayPal portal route covers BLIK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-blik]] → https://developer.paypal.com/blik. The December 26, 2026 BLIK overview covers ecommerce eligibility, mobile banking approval, automatic capture and webhook confirmation. It links to separate Orders v2 API and JavaScript SDK integration guides without specifying an SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the blik overview specify, and what integration or eligibility limits apply?

The payer must be in Poland (PL). Sellers must be in one of the 33 countries enumerated at line 38 and onboarded before accepting payments. Progressive onboarding is unsupported. Orders require PLN and CAPTURE intent. The overview permits full, partial and multiple refunds within 13 months of capture. The separate December payment-methods comparison reports 180 days, a documented conflict. BLIK is a push payment requiring individual payer approval with a six-digit banking-app code. Vaulting, saved methods, one-click checkout, later merchant-initiated collection and separate authorization are unavailable. PayPal captures automatically on approval, which may occur after checkout closes. Fulfill on PAYMENT.CAPTURE.COMPLETED. PAYMENT.CAPTURE.DECLINED means failure. The payer's return is only a hint.

### 2. PayPal developer portal · Integrate BLIK using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-blik-js-sdk.md) · [December evidence](../../../../raw/paypal-new/blik/js-sdk-2026-12-26.md) · Lines 6, 8, 11, 14, 18, 20, 24, 25, 26, 27, 28, 36, 43, 49, 51, 53, 55, 58, 70, 87, 111, 112, 117, 139, 143, 168, 172, 187, 189, 194, 213, 217, 219, 223, 224, 225, 226

[July comparison](../../../../raw/paypal-new/sdk/blik-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate BLIK using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-blik-js-sdk]] → https://developer.paypal.com/blik/js-sdk. The December 26, 2026 JavaScript SDK v6 guide covers PayPal-hosted BLIK checkout fields and button, one-time payment sessions, pop-up approval, server-side Orders v2 creation and webhook confirmation.

**PASS**  For blik, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard sellers upfront, including partner-managed sellers. Progressive onboarding is unsupported. The payer must be in Poland and the order in PLN. Load v6 core, initialize the blik-payments component with the client ID and check findEligibleMethods for PLN and isEligible("blik") before rendering. Remove sandbox-only testBuyerCountry when going live. Create a one-time BLIK session, mount the hosted full-name field, validate it and start the pop-up directly from the button click. The server creates the order with ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically when the payer approves. Manual capture in onApprove returns 422 ORDER_COMPLETION_IN_PROGRESS. Instead, retrieve the order using data.orderId and show success only when purchase units exist, each has captures and every capture is COMPLETED. Otherwise show pending and await the webhook. Approval can occur after checkout closes. Verify webhook signatures server-side with the registered webhook ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED alone is insufficient. PAYMENT.CAPTURE.DECLINED requires withholding fulfillment and suggesting retry or another method. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal missed the capture window, canceled and refunded the order. Notify the payer.

### 3. PayPal developer portal · Integrate BLIK using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-blik-orders-api.md) · [December evidence](../../../../raw/paypal-new/blik/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 22, 23, 24, 25, 29, 33, 38, 40, 41, 43, 44, 47, 48, 49, 50, 51, 59, 72, 74, 80, 81, 82, 83, 87, 116, 118, 122, 124, 128, 129, 161, 164, 169, 173, 179, 180, 181, 182

[July comparison](../../../../raw/paypal-new/api/orders-v2/blik-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate BLIK using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-blik-orders-api]] → https://developer.paypal.com/blik/orders-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled server-side checkout, BLIK order creation, payer redirection, automatic capture and asynchronous payment confirmation. It excludes refund integration.

**PASS**  For blik, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers before accepting payments, including partner-managed sellers. Progressive onboarding is unsupported. Obtain sandbox credentials and an access token. The payer must be in Poland. Collect the account holder's full name and POST /v2/checkout/orders with bearer authentication and a unique PayPal-Request-Id per order for duplicate prevention. Set intent to CAPTURE, processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL, payment_source.blik.country_code to PL, payment_source.blik.name to the full name and the purchase-unit amount in PLN. The example places return and cancellation URLs under payment_source.blik.experience_context. Consumer IP and user agent are optional risk inputs. Successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action URL. The payer authenticates and approves in BLIK, and PayPal automatically captures on approval without a separate capture call. Approval can occur after checkout closes. The return alone proves nothing about capture. Verify webhook signatures server-side using the registered webhook ID and match resource.supplementary_data.related_ids.order_id to the saved order ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release goods or services exactly once. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and suggest retry or another method. For missed or delayed webhooks only, use rate-limited GET /v2/checkout/orders/{id} polling to check for COMPLETED. Missing country code produces 400. Missing processing instruction, an unenrolled seller or payment denial can produce 422.

## Positions 4–6

[Evidence and questions](queries/q04-06/ea17b952c8ee/input.json) · [Reviewer answers](queries/q04-06/ea17b952c8ee/answer.json)

### 4. PayPal developer portal · Accept Alfamart payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-alfamart.md) · [December evidence](../../../../raw/paypal-new/alfamart-2026-12-26.md) · Lines 11, 15, 17, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 40, 43, 44, 45, 47, 53, 55, 57, 59

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Alfamart payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-alfamart]] → https://developer.paypal.com/alfamart. The December 26, 2026 overview covers Alfamart cash vouchers for ecommerce, eligibility, payment capabilities, the payment and fulfillment lifecycle, and the choice between Orders v2 API and JavaScript SDK integrations.

**PASS**  Which buyer and seller locations, currency and refund conditions does the alfamart overview specify, and what integration or eligibility limits apply?

Buyers must be in Indonesia and sellers in Australia, Canada, Mexico or the United States. Presentment and processing use IDR, with USD settlement at T+3. Refunds and disputes are unsupported, and vaulting is unavailable. Alfamart is a push payment requiring buyer authorization for each transaction. Sellers cannot pull funds. The intent is CAPTURE. Required buyer information includes country code, email, full name and phone number. The server creates an Orders v2 order and redirects the buyer through the returned payer-action link to obtain a code for cash payment in-store. The overview says PayPal captures automatically after payment. Fulfill only after PAYMENT.CAPTURE.COMPLETED, since the buyer's return does not confirm success. The JavaScript SDK option checks eligibility, renders the button and starts payment. The overview specifies no SDK version.

### 5. PayPal developer portal · Integrate Alfamart using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-alfamart-js-sdk.md) · [December evidence](../../../../raw/paypal-new/alfamart/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 25, 26, 27, 28, 32, 43, 51, 53, 56, 57, 60, 70, 71, 72, 73, 113, 117, 121, 143, 147, 172, 176, 202, 206, 210, 214, 215, 216, 217, 218, 224, 227, 228

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Alfamart using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-alfamart-js-sdk]] → https://developer.paypal.com/alfamart/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 for PayPal-rendered Alfamart buttons, eligibility checks, hosted name collection, pop-up approval and server-side Orders v2 integration. Merchant-built checkout has a separate Orders v2 guide.

**PASS**  For alfamart, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Sellers must request Alfamart approval and configure their business accounts to accept payments and convert them to their default currency. Partners must complete seller onboarding before payments. Progressive Onboarding is unsupported. Load SDK v6 core with the appropriate environment and client ID, include alfamart-payments, and check eligibility for the seller account, buyer country and IDR currency before rendering. testBuyerCountry is sandbox-only. Use a one-time payment session, validate the hosted full-name field, collect email and phone separately, and start the pop-up directly from the click handler. The server creates the Orders v2 order with processing_instruction set to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal completes the order automatically upon buyer approval. Read the order in onApprove and skip manual capture, which returns 422 ORDER_COMPLETION_IN_PROGRESS. Approval and an order status of COMPLETED alone cannot establish payment success. Fulfill idempotently only after a server-verified PAYMENT.CAPTURE.COMPLETED webhook or confirmation that the capture status is COMPLETED. Ignore invalid signatures. A declined capture does not permit fulfillment. For CHECKOUT.PAYMENT-APPROVAL.REVERSED, the guide says PayPal cancels the order and refunds the buyer when capture did not occur in time. This reversal is distinct from ordinary refund support.

### 6. PayPal developer portal · Integrate Alfamart using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-alfamart-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/alfamart/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 19, 20, 21, 22, 23, 25, 29, 33, 38, 43, 44, 49, 72, 99, 110, 111, 112, 113, 114, 118, 120, 124, 126, 130, 131, 132, 164, 169, 174, 178, 184, 185, 186, 187, 188

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Alfamart using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-alfamart-orders-v2-api]] → https://developer.paypal.com/alfamart/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-built checkout, server-side Alfamart order creation, buyer redirection, automatic capture and asynchronous payment confirmation. Its examples use the sandbox.

**PASS**  For alfamart, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Complete seller onboarding before accepting payments. Progressive onboarding is unsupported. Buyers must be in Indonesia and presentment and processing must use IDR. Subscribe to capture completion and decline webhooks. The server sends an authenticated POST to /v2/checkout/orders with intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, an IDR purchase amount and payment_source.alfamart containing country_code ID, email, full name and phone with country code and national number. experience_context is optional. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect through the returned payer-action href without constructing the URL. The buyer obtains a code and pays cash in-store. This guide attributes automatic capture to Alfamart upon buyer approval, while the overview attributes it to PayPal after in-store payment. Neither calls for separate merchant capture. Approval can occur after checkout closes. Verify webhook signatures server-side, ignore invalid events, match resource.supplementary_data.related_ids.order_id to the saved ID and fulfill idempotently on PAYMENT.CAPTURE.COMPLETED. Notify the buyer and release the goods or service after success. For CHECKOUT.ORDER.DECLINED or PAYMENT.CAPTURE.DECLINED, inform the buyer and offer another method. If an event is late or missing, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. An order marked COMPLETED can represent a decline. While PAYER_ACTION_REQUIRED persists, wait and do not fulfill.

The Orders v2 guide and overview differ in their attribution and timing of automatic capture. The source summary explicitly preserves that distinction. Both require confirmed capture success before fulfillment.

## Positions 7–9

[Evidence and questions](queries/q07-09/7312cb7d7d40/input.json) · [Reviewer answers](queries/q07-09/7312cb7d7d40/answer.json)

### 7. PayPal developer portal · Bizum

[Source](../../../../wiki/sources/paypal/source-paypal-portal-bizum.md) · [December evidence](../../../../raw/paypal-new/bizum-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 33, 37, 47, 48, 49, 53, 54, 60, 64, 65, 66, 67, 71, 72

**PASS**  Which December 26, 2026 PayPal portal route covers Bizum and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-bizum]] → https://developer.paypal.com/bizum. The December 26, 2026 Bizum overview covers ecommerce eligibility, payment approval, automatic capture, webhook confirmation, settlement and refunds. It identifies Orders v2 and the JavaScript SDK as integration options without specifying an SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the bizum overview specify, and what integration or eligibility limits apply?

Payers must be in Spain (ES). Sellers must be in one of the 29 countries explicitly listed at line 37 and onboarded before accepting payments. Progressive onboarding is unsupported. Orders require EUR and CAPTURE intent. Bizum is a push payment method requiring payer approval in the banking app for every payment. Vaulting, saved payment methods, one-click checkout and subsequent merchant pulls are unavailable. PayPal captures automatically on approval, with no separate authorization and capture step. Approval can occur after checkout closes, so PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DECLINED is authoritative. The transfer is real time, while settlement is T+3. Full, partial and multiple refunds are supported within 12 months of capture using the capture’s refund link.

### 8. PayPal developer portal · Integrate Bizum using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-bizum-js-sdk.md) · [December evidence](../../../../raw/paypal-new/bizum/js-sdk-2026-12-26.md) · Lines 7, 8, 11, 14, 18, 20, 24, 26, 27, 28, 29, 30, 31, 39, 46, 52, 54, 58, 59, 61, 73, 86, 90, 114, 115, 120, 142, 146, 155, 157, 158, 159, 171, 175, 189, 190, 191, 192, 197, 216, 220, 222, 226, 227, 228, 229, 235, 237

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Bizum using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-bizum-js-sdk]] → https://developer.paypal.com/bizum/js-sdk. The December 26, 2026 guide documents JavaScript SDK v6 for PayPal-hosted Bizum checkout components, server-side Orders v2 creation and webhook confirmation.

**PASS**  For bizum, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Contact the account manager before integration and onboard sellers before payment. Progressive onboarding is unsupported. Use EUR for payers in Spain. Initialize SDK v6 with the bizum-payments component, check seller and payer eligibility through findEligibleMethods and isEligible("bizum") before rendering, and use testBuyerCountry only in sandbox. Create a one-time payment session, mount the hosted full-name field and button, validate the field and start the popup directly from the click handler with the createOrder promise. The server sets processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically when the payer approves. Calling capture again in onApprove produces HTTP 422 ORDER_COMPLETION_IN_PROGRESS. Instead, retrieve the order and show success only when purchase units exist, each contains captures and every capture is COMPLETED. Otherwise show pending and await the webhook. Approval can occur after checkout closes. Verify webhook signatures server-side with the registered listener ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED alone does not establish capture. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and suggest retrying or another method. On CHECKOUT.PAYMENT-APPROVAL.REVERSED, notify the payer that PayPal missed the capture window, canceled and refunded the order.

### 9. PayPal developer portal · Integrate Bizum using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-bizum-orders-api.md) · [December evidence](../../../../raw/paypal-new/bizum/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 23, 24, 25, 26, 27, 28, 29, 37, 42, 45, 47, 48, 74, 75, 76, 82, 83, 84, 85, 89, 93, 94, 120, 122, 126, 128, 132, 133, 165, 168, 173, 177, 183, 184, 185, 186

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Bizum using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-bizum-orders-api]] → https://developer.paypal.com/bizum/orders-api. The December 26, 2026 Orders v2 API guide covers server-controlled Bizum checkout, order creation, payer redirection, automatic capture and webhook-confirmed fulfillment. Browser-hosted components belong to the separate JavaScript SDK guide. Refunds are outside this guide’s scope.

**PASS**  For bizum, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Contact the account manager first, onboard sellers before accepting payments and configure authenticated API access and a webhook listener. Progressive onboarding is unsupported. Collect the payer’s full name and POST /v2/checkout/orders with a unique PayPal-Request-Id, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, payment_source.bizum.country_code ES, payment_source.bizum.name.full_name and a EUR purchase-unit amount. Authentication methods and phone country code are optional. Success returns 201 Created with PAYER_ACTION_REQUIRED. Retrying with the same request ID returns 200 OK and the original order. Save its ID and redirect to the returned payer-action URL. PayPal captures automatically upon Bizum approval, which can occur after checkout closes. The browser return does not prove payment. Verify webhook signatures server-side using the registered listener ID, match resource.supplementary_data.related_ids.order_id to the saved order ID and process fulfillment idempotently. Only PAYMENT.CAPTURE.COMPLETED authorizes confirming payment to the payer and releasing goods or services. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and suggest retrying or another method. If a webhook is delayed or missed, rate-limited GET /v2/checkout/orders/{id} polling is an optional fallback to check for COMPLETED. The guide still directs fulfillment after the completion webhook. A missing country code produces HTTP 400. Missing automatic-capture instructions, an unonboarded seller or payment denial produce HTTP 422.

Line 173 incorrectly attributes the order ID to step 1. The create-order response in step 3 supplies it at lines 89–94. The source summary correctly identifies this cross-reference error.

## Positions 10–12

[Evidence and questions](queries/q10-12/9a3a2796abeb/input.json) · [Reviewer answers](queries/q10-12/9a3a2796abeb/answer.json)

### 10. PayPal developer portal · Accept DOKU payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-doku.md) · [December evidence](../../../../raw/paypal-new/doku-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 43, 44, 45, 47, 53, 55, 57, 59

**PASS**  Which December 26, 2026 PayPal portal route covers Accept DOKU payments and what is its scope?

[[paypal-index]] and [[paypal-apm]] lead to [[source-paypal-portal-doku]] at https://developer.paypal.com/doku. The December 26, 2026 overview covers DOKU digital-wallet payments for Indonesian ecommerce buyers, eligibility, capabilities, payment confirmation and the choice between Orders v2 API and JavaScript SDK integrations. The overview does not specify an SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the doku overview specify, and what integration or eligibility limits apply?

Buyers must be in Indonesia. The 33 eligible seller countries listed on line 26 comprise all EU members except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Presentment and processing require IDR. Settlement is in USD at T+3. Refunds, disputes and vaulting are unsupported. Buyers must provide their country code, email, full name and phone number. DOKU requires CAPTURE intent and buyer authorization for each push payment. Sellers cannot pull funds. The server creates an Orders v2 order, the buyer approves in DOKU and PayPal captures automatically. Fulfillment requires PAYMENT.CAPTURE.COMPLETED. The buyer's return alone does not confirm payment. The SDK option checks eligibility before displaying the button.

### 11. PayPal developer portal · Integrate DOKU using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-doku-js-sdk.md) · [December evidence](../../../../raw/paypal-new/doku/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 25, 26, 27, 28, 36, 43, 47, 50, 52, 55, 56, 59, 69, 70, 71, 72, 88, 112, 116, 120, 142, 146, 171, 175, 201, 209, 213, 214, 215, 216, 217, 223, 226, 227

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate DOKU using the JavaScript SDK and what is its scope?

[[paypal-index]] and [[paypal-apm]] lead to [[source-paypal-portal-doku-js-sdk]] at https://developer.paypal.com/doku/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time DOKU checkout, eligibility checks, hosted fields, button rendering, pop-up approval and server-side Orders v2 integration. Custom checkout has a separate Orders v2 guide.

**PASS**  For doku, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request DOKU enablement and configure the business account to accept payments and convert currencies. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Load /web-sdk/v6/core and initialize with a browser-safe client ID and doku-payments. Check seller onboarding, buyer country and order currency using findEligibleMethods and isEligible("doku") before rendering. The sample uses IDR and sandbox-only testBuyerCountry ID, which must be removed in live. Create a one-time payment session. The hosted field collects only the full name, so collect email and phone separately and send them through the server. Validate and start the pop-up in the same click handler without awaiting the order promise first. The server sets ORDER_COMPLETE_ON_PAYMENT_APPROVAL and PayPal captures automatically upon approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill only on PAYMENT.CAPTURE.COMPLETED because the buyer can close checkout before the callback runs. CHECKOUT.ORDER.APPROVED alone is insufficient. Order or capture declines do not authorize fulfillment. On CHECKOUT.PAYMENT-APPROVAL.REVERSED, PayPal cancels an approved order that was not captured in time and refunds the buyer. This timeout reversal is distinct from ordinary refund support.

### 12. PayPal developer portal · Integrate DOKU using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-doku-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/doku/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 21, 22, 23, 24, 25, 26, 28, 32, 36, 41, 43, 46, 47, 51, 52, 57, 58, 75, 102, 113, 114, 115, 116, 117, 121, 123, 127, 131, 132, 133, 163, 168, 173, 177, 183, 184, 185, 186, 187

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate DOKU using the Orders v2 API and what is its scope?

[[paypal-index]] and [[paypal-apm]] lead to [[source-paypal-portal-doku-orders-v2-api]] at https://developer.paypal.com/doku/orders-v2-api. The December 26, 2026 guide covers server-side DOKU order creation through Orders v2 for custom checkout, buyer redirection, automatic capture, asynchronous confirmation and fulfillment. PayPal-rendered buttons belong to the separate JavaScript SDK guide.

**PASS**  For doku, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request DOKU enablement. Partners must onboard sellers before payment, and Progressive Onboarding is unsupported. Buyers must be in Indonesia and presentment and processing must use IDR. Subscribe to capture completion and decline webhooks. Send an authenticated POST to /v2/checkout/orders with intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, an IDR purchase amount and payment_source.doku containing country_code ID, email, name.full_name and a phone object with country_code and national_number. experience_context is optional. Missing buyer country returns 400. Missing processing_instruction or an unenrolled seller returns 422. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID, redirect using the returned payer-action URL and do not fulfill while approval is pending. The buyer authenticates and approves in DOKU, potentially after closing checkout. PayPal captures automatically without a separate capture call. Match resource.supplementary_data.related_ids.order_id to the saved ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, notify the buyer and offer another method. Inspect most_recent_errors for an order decline. If a webhook is missing or late, GET /v2/checkout/orders/{id} and check for COMPLETED, respecting polling rate limits. Webhooks remain the primary confirmation signal.

## Positions 13–15

[Evidence and questions](queries/q13-15/528cf30b76a2/input.json) · [Reviewer answers](queries/q13-15/528cf30b76a2/answer.json)

### 13. PayPal developer portal · Accept Dragonpay payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-dragonpay.md) · [December evidence](../../../../raw/paypal-new/dragonpay-2026-12-26.md) · Lines 11, 15, 19, 23, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 52, 53, 54, 58, 59, 60, 62, 68, 70, 72, 74

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Dragonpay payments and what is its scope?

The December 26, 2026 overview is https://developer.paypal.com/dragonpay, reached through [[paypal-apm]] → [[source-paypal-portal-dragonpay]]. It covers Dragonpay ecommerce bank redirects, eligibility, payment capabilities, lifecycle and the choice between Orders v2 API and JavaScript SDK integration. The overview does not specify an SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the dragonpay overview specify, and what integration or eligibility limits apply?

Buyers must be in the Philippines (PH). Sellers must be in one of the 33 countries listed at line 30, covering EU members except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Philippine sellers are excluded. Presentment and processing use PHP, with USD settlement at T+3. Refunds, disputes and vaulting are unsupported. Each payment requires a new order, buyer authorization, CAPTURE intent, country code, email, full name and phone number. Buyers pay by bank transfer or cash. Merchants cannot pull funds or offer saved-method or one-click checkout. Orders v2 uses server-created orders and redirects, while the SDK checks eligibility and renders the button. PayPal captures automatically upon approval. Fulfill on PAYMENT.CAPTURE.COMPLETED even if the buyer never returns.

### 14. PayPal developer portal · Integrate Dragonpay using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-dragonpay-js-sdk.md) · [December evidence](../../../../raw/paypal-new/dragonpay/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 25, 26, 27, 28, 29, 34, 45, 53, 55, 58, 59, 62, 73, 74, 75, 79, 90, 94, 124, 130, 158, 162, 195, 199, 225, 233, 237, 238, 239, 240, 241, 247, 248, 250, 251

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Dragonpay using the JavaScript SDK and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/dragonpay/js-sdk, reached through [[paypal-apm]] → [[source-paypal-portal-dragonpay-js-sdk]]. It documents JavaScript SDK v6 checkout for one-time Dragonpay pop-up payments, with eligibility checks, hosted fields, a payment button and server-side Orders v2 creation.

**PASS**  For dragonpay, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Dragonpay enablement approval. Partners must onboard sellers before accepting payments. Progressive Onboarding is unsupported. Configure the business account to accept and convert payments. Buyers must be in the Philippines and pay in PHP. Load the v6 core SDK, initialize dragonpay-payments and check seller and buyer eligibility before rendering. Use testBuyerCountry PH only in sandbox and switch to live credentials and the live SDK URL for production. Collect hosted full name and email fields and separate phone inputs. Create a base order without payment_source, set ORDER_COMPLETE_ON_PAYMENT_APPROVAL and pass the phone alongside the order ID. After validation, start the pop-up in the same click handler with the unawaited order promise. PayPal automatically captures and completes the order on approval. Read the order in onApprove. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill idempotently only on a server-verified PAYMENT.CAPTURE.COMPLETED webhook. Ignore invalid signatures. Buyer approval, CHECKOUT.ORDER.APPROVED and browser return are insufficient, and onApprove may never run. Declines do not authorize fulfillment. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal cancels an approved order that was not captured in time and refunds the buyer.

### 15. PayPal developer portal · Integrate Dragonpay using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-dragonpay-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/dragonpay/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 21, 22, 23, 24, 25, 27, 31, 35, 40, 42, 43, 46, 47, 48, 52, 57, 58, 75, 101, 102, 113, 114, 115, 116, 117, 118, 122, 124, 128, 130, 134, 135, 136, 168, 173, 178, 182, 189, 191, 192

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Dragonpay using the Orders v2 API and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/dragonpay/orders-v2-api, reached through [[paypal-apm]] → [[source-paypal-portal-dragonpay-orders-v2-api]]. It covers custom checkout using the Orders v2 API for server-side Dragonpay order creation, buyer redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For dragonpay, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request Dragonpay enablement approval. Partners must onboard sellers before they accept payments. Progressive Onboarding is unsupported. Obtain an access token and subscribe to webhooks. Buyers must be in the Philippines, with PHP presentment and processing. The server sends an authenticated POST to /v2/checkout/orders with PayPal-Request-Id, CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the PHP purchase amount and payment_source.dragonpay. Required buyer fields are country_code PH, email, name.full_name and phone.national_number. The phone calling code and experience_context.authentication_methods are optional. A new order returns 201, while a retry with the same request ID returns 200. Both return PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action URL. Pending approval does not permit fulfillment. Dragonpay captures automatically when the buyer approves, without a separate capture call. Approval can occur after checkout closes. Verify webhook signatures server-side, ignore failed verification and make fulfillment idempotent. Match capture events through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, inform the buyer and offer another method. For delayed or missing webhooks, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Order-level COMPLETED alone can also represent a decline.

## Positions 16–18

[Evidence and questions](queries/q16-18/1e9c6c5a3ad7/input.json) · [Reviewer answers](queries/q16-18/1e9c6c5a3ad7/answer.json)

### 16. PayPal developer portal · Accept Estonia Banks payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-estonia-banks.md) · [December evidence](../../../../raw/paypal-new/estonia-banks-2026-12-26.md) · Lines 6, 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 44, 45, 46, 48, 54, 56, 58, 60

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Estonia Banks payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-estonia-banks]] → https://developer.paypal.com/estonia-banks. The December 26, 2026 overview covers Estonia Banks ecommerce push transfers, eligibility, payment capabilities and the choice between server-side Orders v2 and JavaScript SDK checkout. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the estonia-banks overview specify, and what integration or eligibility limits apply?

Buyers must be in Estonia. Eligible sellers are in all EU member countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. The complete seller list is on line 26. Presentment, processing and settlement use EUR, with settlement at T+3. Refunds, disputes and vaulting are unsupported. Buyers authorize each transfer through a bank redirect. Sellers cannot pull funds. The payment requires CAPTURE intent, buyer country code and full name. PayPal captures automatically after approval. Fulfill only after receiving PAYMENT.CAPTURE.COMPLETED. The buyer's return does not confirm payment. Orders v2 supports server-created orders and redirects. The SDK checks eligibility and renders the payment button.

### 17. PayPal developer portal · Integrate Estonia Banks using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-estonia-banks-js-sdk.md) · [December evidence](../../../../raw/paypal-new/estonia-banks/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 23, 25, 26, 30, 41, 49, 51, 54, 55, 58, 68, 69, 70, 87, 111, 115, 119, 141, 145, 170, 174, 208, 212, 213, 214, 215, 216, 222, 225, 226

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Estonia Banks using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-estonia-banks-js-sdk]] → https://developer.paypal.com/estonia-banks/js-sdk. The December 26, 2026 guide covers one-time Estonia Banks payments using JavaScript SDK v6 for a PayPal-rendered button, hosted name field and popup approval, with server-side Orders v2 order creation.

**PASS**  For estonia-banks, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Estonia Banks approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept and convert payments and observe the alternative payment methods agreement. Load the v6 core SDK with the estoniabank-payments component. Check EUR eligibility with findEligibleMethods and isEligible("estonia_banks") before rendering. Eligibility depends on seller enablement, buyer country and currency. Use testBuyerCountry EE only in sandbox and switch to the live SDK URL and client ID for production. Validate the hosted full name field and start the popup directly from the button click. The server supplies EE and ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal automatically completes and captures on approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Verify webhook signatures server-side and ignore failed verification. Fulfill only on PAYMENT.CAPTURE.COMPLETED, since the buyer may close the page before onApprove runs. Approval alone is insufficient. A declined capture prevents fulfillment. If approval is reversed because capture was late, PayPal cancels the order and refunds the buyer.

### 18. PayPal developer portal · Integrate Estonia Banks using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-estonia-banks-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/estonia-banks/orders-v2-api-2026-12-26.md) · Lines 6, 11, 15, 19, 20, 21, 22, 23, 24, 26, 30, 34, 39, 41, 42, 44, 45, 49, 50, 55, 56, 57, 58, 59, 68, 90, 101, 102, 103, 107, 109, 113, 115, 119, 120, 121, 151, 156, 161, 165, 171, 172, 173, 174, 175

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Estonia Banks using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-estonia-banks-orders-v2-api]] → https://developer.paypal.com/estonia-banks/orders-v2-api. The December 26, 2026 Orders v2 guide covers merchant-built checkout, server-side order creation, buyer redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For estonia-banks, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers for Estonia Banks in advance. Progressive onboarding is unsupported. Buyers must be in Estonia and presentment and processing must use EUR. Subscribe to webhooks. The server sends an authenticated POST to /v2/checkout/orders with a PayPal-Request-Id, CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the EUR purchase amount and payment_source.estonia_banks containing country_code EE and name.full_name. experience_context is optional. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID, redirect using the returned payer-action URL and wait without fulfilling. Estonia Banks captures automatically on buyer approval. Do not call capture separately. Approval may occur after the checkout page closes. Verify webhook signatures server-side, discard failed verification and match capture events using resource.supplementary_data.related_ids.order_id or order declines using resource.id. On PAYMENT.CAPTURE.COMPLETED, notify the buyer and release the goods or service. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, inform the buyer and offer another method. Inspect most_recent_errors for an order decline. For late or missing webhooks, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Top-level COMPLETED can also represent a declined payment.

## Positions 19–21

[Evidence and questions](queries/q19-21/80cae2d1e313/input.json) · [Reviewer answers](queries/q19-21/80cae2d1e313/answer.json)

### 19. PayPal developer portal · Accept Fiuu Cash payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-fiuu-cash.md) · [December evidence](../../../../raw/paypal-new/fiuu-cash-2026-12-26.md) · Lines 1, 2, 11, 15, 17, 21, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 49, 50, 51, 55, 56, 57, 59, 65, 67, 69, 71

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Fiuu Cash payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-fiuu-cash]] → https://developer.paypal.com/fiuu-cash. The December 26, 2026 overview covers Fiuu Cash ecommerce payments, eligibility, capabilities, payment states and the choice between Orders v2 API and JavaScript SDK integration. Buyers receive a payment code and pay cash at participating Malaysian 7-Eleven outlets without needing a bank account or credit card.

**PASS**  Which buyer and seller locations, currency and refund conditions does the fiuu-cash overview specify, and what integration or eligibility limits apply?

Buyers must be in Malaysia (MY). Sellers must be in Australia (AU), Canada (CA), Mexico (MX) or the United States (US). Presentment and processing require MYR, with USD settlement four days after the transaction (T+4). Refunds, disputes, vaulting, saved payment methods and one-click checkout are unsupported. Each push payment requires a new code and buyer authorization. Sellers cannot pull funds. CAPTURE intent, buyer country code and full name are required. Orders v2 supports server-side creation and buyer redirection. The JavaScript SDK checks eligibility, renders the button and starts payment, with no SDK version specified in this overview. PayPal captures automatically upon approval. Fulfill on PAYMENT.CAPTURE.COMPLETED, since approval can occur after checkout closes. PAYER_ACTION_REQUIRED remains unpaid, while PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED indicates failure.

### 20. PayPal developer portal · Integrate Fiuu Cash using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-fiuu-cash-js-sdk.md) · [December evidence](../../../../raw/paypal-new/fiuu-cash/js-sdk-2026-12-26.md) · Lines 1, 2, 7, 8, 11, 14, 18, 22, 25, 26, 27, 28, 29, 33, 44, 46, 54, 56, 59, 60, 63, 74, 75, 76, 92, 116, 117, 122, 144, 148, 173, 177, 203, 207, 211, 215, 216, 217, 218, 219, 225, 226, 227, 228, 229

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Fiuu Cash using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-fiuu-cash-js-sdk]] → https://developer.paypal.com/fiuu-cash/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time Fiuu Cash checkout, including eligibility, hosted full-name entry, button rendering, pop-up approval, server-side Orders v2 creation and payment confirmation.

**PASS**  For fiuu-cash, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Fiuu Cash enablement approval. Partners must onboard sellers before payment, with no Progressive Onboarding. Sellers must configure their PayPal business accounts to accept payments and convert them to their default currency. Buyers must be in Malaysia and pay in MYR. Load the v6 core SDK, initialize fiuu-cash-payments and check findEligibleMethods with MYR and isEligible("fiuu_cash") before rendering. Use testBuyerCountry MY only in sandbox and remove it when switching to live credentials and the live SDK. Create a one-time session, validate the hosted full-name field and start the pop-up in the same click handler, passing the unawaited createOrder() promise. The server creates an Orders v2 order with ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically upon buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill idempotently only after a server-verified PAYMENT.CAPTURE.COMPLETED webhook or confirmation that the capture status is COMPLETED. Ignore invalid webhook signatures. Approval, browser return and order-level COMPLETED alone cannot establish payment success. The buyer can close checkout before the callback runs. Order or capture declines prevent fulfillment. CHECKOUT.PAYMENT-APPROVAL.REVERSED means capture was untimely and PayPal cancels the order and refunds the buyer, a distinct reversal outcome from ordinary refund support.

### 21. PayPal developer portal · Integrate Fiuu Cash using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-fiuu-cash-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/fiuu-cash/orders-v2-api-2026-12-26.md) · Lines 1, 2, 6, 7, 8, 11, 15, 19, 22, 23, 24, 25, 26, 28, 32, 36, 41, 43, 44, 47, 48, 53, 59, 60, 61, 69, 89, 100, 101, 105, 107, 111, 113, 117, 118, 119, 151, 156, 161, 165, 171, 172, 173, 174, 175

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Fiuu Cash using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-fiuu-cash-orders-v2-api]] → https://developer.paypal.com/fiuu-cash/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-built checkout, server-side order creation, redirection to Fiuu Cash for approval, automatic PayPal capture and asynchronous payment confirmation through webhooks.

**PASS**  For fiuu-cash, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request Fiuu Cash approval, obtain an access token and subscribe to webhooks. Partners must onboard sellers before accepting payments. Progressive Onboarding is unsupported. The buyer must be in Malaysia, with MYR presentment and processing. Collect the buyer's full name and country code. Send an authenticated POST to /v2/checkout/orders with PayPal-Request-Id, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the MYR purchase amount and payment_source.fiuu_cash containing country_code MY and name. A new order returns 201 Created and a retry with the same request ID returns 200 OK. Both return PAYER_ACTION_REQUIRED, which means approval is pending and fulfillment must wait. Save the order ID and redirect to the returned payer-action href without constructing it yourself. PayPal captures automatically upon approval. Do not call capture separately. Approval can occur after checkout closes. Verify webhook signatures server-side, discard invalid events and fulfill idempotently. Match capture events using resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED using resource.id. PAYMENT.CAPTURE.COMPLETED authorizes fulfillment and buyer notification. For PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, inform the buyer and offer another method. If webhooks are late or missing, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Order-level COMPLETED alone can also represent a decline.

## Positions 22–24

[Evidence and questions](queries/q22-24/8c6eb5cfd2e8/input.json) · [Reviewer answers](queries/q22-24/8c6eb5cfd2e8/answer.json)

### 22. PayPal developer portal · Floa

[Source](../../../../wiki/sources/paypal/source-paypal-portal-floa.md) · [December evidence](../../../../raw/paypal-new/floa-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 34, 38, 42, 44, 50, 51, 52, 56, 57, 61, 63, 65, 67

**PASS**  Which December 26, 2026 PayPal portal route covers Floa and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-floa]] → https://developer.paypal.com/floa. The December 26, 2026 overview covers Floa pay later, eligibility, payment lifecycle and the choice between the Orders v2 API and JavaScript SDK. Buyers can pay in 3, 4, 10 or 12 installments. Sellers receive payment through PayPal.

**PASS**  Which buyer and seller locations, currency and refund conditions does the floa overview specify, and what integration or eligibility limits apply?

Eligible buyers are in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain. The 33 eligible seller countries listed at line 38 comprise every EU country except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Floa supports EUR ecommerce payments with CAPTURE intent only. Settlement is three days after the transaction. Refunds and vaulting are unsupported. Each payment requires payer approval, so subsequent merchant pulls, saved payment methods and one-click checkout are unavailable. PayPal captures automatically on approval, with no separate authorization and capture step. Approval can occur after checkout closes. Fulfill on PAYMENT.CAPTURE.COMPLETED, never on a browser return or PAYMENT.CAPTURE.DECLINED.

### 23. PayPal developer portal · Integrate Floa using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-floa-js-sdk.md) · [December evidence](../../../../raw/paypal-new/floa/js-sdk-2026-12-26.md) · Lines 7, 8, 11, 14, 18, 26, 29, 30, 31, 32, 33, 34, 42, 49, 51, 59, 63, 64, 66, 83, 102, 126, 132, 139, 143, 144, 157, 161, 186, 190, 205, 206, 207, 212, 231, 235, 237, 241, 242, 243, 244, 250, 252

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Floa using the JavaScript SDK and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-floa-js-sdk]] → https://developer.paypal.com/floa/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6, PayPal-hosted checkout components, pop-up approval, server-side Orders v2 creation and webhook confirmation.

**PASS**  For floa, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Floa enablement first. Partners must onboard sellers before payment because progressive onboarding is unavailable. Use EUR and a payer in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain. Load the v6 core SDK with floa-payments and check seller and payer eligibility through findEligibleMethods and isEligible("floa_pay") before rendering. testBuyerCountry is sandbox-only. The SDK hosts the full-name field. The merchant collects birth date and installment count. The server must supply all three in payment_source.floa_pay, although the browser sample omits the hosted name value. Validate and start the pop-up within the same click handler. Set processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL so PayPal captures automatically. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. In onApprove, retrieve the order and show success only when every purchase unit has captures and every capture is COMPLETED. Otherwise show pending. Approval can occur after checkout closes. Verify webhook signatures server-side using the registered listener ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED alone is insufficient. Do not fulfill declined captures. Notify the payer if CHECKOUT.PAYMENT-APPROVAL.REVERSED reports that PayPal canceled and refunded an approval it failed to capture within the capture window.

### 24. PayPal developer portal · Integrate Floa using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-floa-orders-api.md) · [December evidence](../../../../raw/paypal-new/floa/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 29, 33, 37, 42, 44, 45, 77, 79, 85, 86, 87, 88, 89, 93, 126, 128, 132, 134, 138, 139, 140, 172, 175, 180, 184, 190, 191, 192, 193

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Floa using the Orders v2 API and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-floa-orders-api]] → https://developer.paypal.com/floa/orders-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled server-side checkout, order creation, redirection to Floa for approval, automatic capture and asynchronous payment confirmation.

**PASS**  For floa, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Obtain Floa approval, REST credentials and an access token, and configure a subscribed webhook listener. Partners must onboard sellers before accepting payments. Progressive onboarding is unavailable. Use EUR and a payer in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain. POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id per order, CAPTURE intent, processing_instruction set to ORDER_COMPLETE_ON_PAYMENT_APPROVAL and the EUR purchase amount. payment_source.floa_pay requires birth_date in YYYY-MM-DD format, two-letter country_code, name.full_name and number_of_installments. Authentication methods are optional. A new request returns 201 and a retry with the same request ID returns 200. Both return PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action href. The payer authenticates and approves in Floa, potentially after closing checkout. PayPal captures automatically. The browser return does not establish payment. Verify webhook signatures server-side before processing and fulfill only once. Match capture events through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release the goods or service. On order or capture decline, withhold fulfillment and suggest retrying or another method. If a webhook is missed or delayed, use GET /v2/checkout/orders/{id} within rate limits as a fallback. Order-level COMPLETED can also represent a decline. Require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount before fulfillment.

## Positions 25–27

[Evidence and questions](queries/q25-27/e9d659771018/input.json) · [Reviewer answers](queries/q25-27/e9d659771018/answer.json)

### 25. PayPal developer portal · GoPay

[Source](../../../../wiki/sources/paypal/source-paypal-portal-gopay.md) · [December evidence](../../../../raw/paypal-new/gopay-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 38, 46, 47, 48, 52, 53, 54, 58, 62, 66, 67

**PASS**  Which December 26, 2026 PayPal portal route covers GoPay and what is its scope?

The December 26, 2026 route is [[paypal-apm]] → [[source-paypal-portal-gopay]] → https://developer.paypal.com/gopay. This is the GoPay wallet overview covering ecommerce eligibility, payment lifecycle, settlement, refunds and restrictions. It identifies Orders v2 and the JavaScript SDK as integration options without specifying an SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the gopay overview specify, and what integration or eligibility limits apply?

The payer must be in Indonesia (ID). The 33 eligible seller countries listed on line 26 comprise the EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Orders use IDR and settle in USD three days after the transaction (T+3). The payer's country code and full name are required. Full, partial and multiple refunds are supported within 30 days of capture. GoPay uses redirect authentication and CAPTURE intent. The payer approves every payment and PayPal captures automatically, with no separate authorization and capture step. Capture can still fail, so the authoritative asynchronous result is PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DECLINED. A browser return is insufficient. Approved payments are described as final, with no disputes or chargebacks. Later wallet pulls, vaulting, saved payment methods, one-click checkout and subscriptions are unavailable.

### 26. PayPal developer portal · Integrate GoPay using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-gopay-js-sdk.md) · [December evidence](../../../../raw/paypal-new/gopay/js-sdk-2026-12-26.md) · Lines 6, 11, 18, 20, 24, 25, 27, 28, 29, 35, 36, 40, 51, 60, 62, 64, 65, 67, 79, 85, 97, 121, 127, 149, 153, 178, 182, 215, 219, 225, 226, 227, 228, 229, 235, 237, 238

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate GoPay using the JavaScript SDK and what is its scope?

The December 26, 2026 route is [[paypal-apm]] → [[source-paypal-portal-gopay-js-sdk]] → https://developer.paypal.com/gopay/js-sdk. This JavaScript SDK v6 guide covers PayPal-hosted GoPay checkout components for one-time payments, server-side Orders v2 creation and webhook confirmation.

**PASS**  For gopay, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard sellers for GoPay before accepting payments, including partner-managed sellers. Progressive onboarding is unsupported. The payer must be in Indonesia and the order must use IDR. Load the v6 core SDK with the appropriate client ID and gopay-payments component. Before rendering, call findEligibleMethods for IDR and check isEligible("gopay"). Eligibility depends on the seller account and payer country. Use testBuyerCountry only in sandbox. Create a one-time payment session, render the hosted full-name field and button, validate the field and start the popup directly from the button click. The server must supply name and country_code in payment_source.gopay and set processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically. In onApprove, read the order and show payment in progress. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. CHECKOUT.ORDER.APPROVED means pending. Verify webhook signatures server-side using the registered webhook ID and fulfill exactly once only on PAYMENT.CAPTURE.COMPLETED. A capture decline requires a new order without fulfillment. For an order decline, inspect most_recent_errors. If the capture window expires without capture, PayPal cancels and refunds the order and sends CHECKOUT.PAYMENT-APPROVAL.REVERSED.

### 27. PayPal developer portal · Integrate GoPay using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-gopay-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/gopay/orders-v2-api-2026-12-26.md) · Lines 11, 15, 17, 21, 22, 24, 25, 26, 27, 29, 33, 37, 42, 44, 45, 47, 48, 51, 52, 59, 72, 74, 78, 79, 83, 112, 118, 122, 124, 128, 129, 130, 162, 167, 172, 176, 183, 185

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate GoPay using the Orders v2 API and what is its scope?

The December 26, 2026 route is [[paypal-apm]] → [[source-paypal-portal-gopay-orders-v2-api]] → https://developer.paypal.com/gopay/orders-v2-api. This Orders v2 API guide covers seller-controlled, server-side GoPay checkout, payer redirection, automatic capture and asynchronous payment confirmation. Browser-hosted SDK components and refund rules belong to separate guides.

**PASS**  For gopay, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers for GoPay before payment, including partner-managed sellers. Progressive onboarding is unsupported. Obtain API authentication, subscribe a server webhook listener, collect the Indonesian payer's full name and use IDR. Send POST /v2/checkout/orders with bearer authorization, a unique PayPal-Request-Id per order for duplicate prevention, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, payment_source.gopay containing country_code ID and name, and the IDR purchase-unit amount. A successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect the payer using the returned payer-action URL. The payer approves in GoPay and PayPal captures automatically. A return to checkout does not confirm payment. Verify webhook signatures server-side using the registered webhook ID and process only verified events. Match capture events through resource.supplementary_data.related_ids.order_id and order declines through resource.id. On PAYMENT.CAPTURE.COMPLETED, notify the payer and fulfill idempotently. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and request a new order. On CHECKOUT.ORDER.DECLINED, inspect most_recent_errors. The guide warns to wait for the completion webhook but expressly permits rate-limited fallback polling for missed or delayed events through GET /v2/checkout/orders/{order_id}. In that fallback, confirm purchase_units[].payments.captures[].status is COMPLETED before fulfillment. Order status alone is insufficient.

## Positions 28–30

[Evidence and questions](queries/q28-30/6e96180579b9/input.json) · [Reviewer answers](queries/q28-30/6e96180579b9/answer.json)

### 28. PayPal developer portal · Indomaret cash payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indomaret.md) · [December evidence](../../../../raw/paypal-new/indomaret-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 45, 46, 47, 51, 52, 53, 57, 61, 65, 66

**PASS**  Which December 26, 2026 PayPal portal route covers Indomaret cash payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-indomaret]] → https://developer.paypal.com/indomaret. The December 26, 2026 Indomaret cash payments overview covers ecommerce eligibility, payment codes, order states, automatic capture, settlement and payment limitations. It links to separate Orders v2 API and JavaScript SDK integration guides.

**PASS**  Which buyer and seller locations, currency and refund conditions does the indomaret overview specify, and what integration or eligibility limits apply?

The payer must be in Indonesia (ID) and the seller in Australia (AU), Canada (CA), Mexico (MX) or the United States (US). Payments require IDR, CAPTURE intent and the payer's country code, email, full name and phone number. Settlement is in USD three days after the transaction (T+3). Each payer-initiated payment requires a new code. Vaulting, saved payment methods, one-click checkout, subscriptions and later merchant-initiated collection are unavailable. An order in PAYER_ACTION_REQUIRED remains unpaid. PayPal captures automatically when the payer pays cash in store, with no separate authorization and capture step. The asynchronous PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DECLINED webhook establishes the result. A browser return is insufficient. Payments are final once paid in store. PayPal refunds, disputes and chargebacks are unsupported. Handle returns outside the payment method.

### 29. PayPal developer portal · Integrate Indomaret using the JavaScript SDK v6

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indomaret-js-sdk.md) · [December evidence](../../../../raw/paypal-new/indomaret/js-sdk-2026-12-26.md) · Lines 15, 19, 21, 25, 28, 29, 30, 31, 32, 33, 35, 39, 40, 44, 55, 57, 69, 72, 84, 90, 105, 129, 132, 136, 163, 165, 169, 194, 198, 231, 235, 241, 242, 243, 244, 245, 251, 253

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Indomaret using the JavaScript SDK v6 and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-indomaret-js-sdk]] → https://developer.paypal.com/indomaret/js-sdk. The December 26, 2026 JavaScript SDK v6 guide covers PayPal-hosted checkout components for one-time Indomaret cash payments, server-side Orders v2 creation and asynchronous payment confirmation.

**PASS**  For indomaret, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Indomaret enablement approval. Partners must onboard sellers before payment because progressive onboarding is unsupported. Load the JavaScript SDK v6 core with the appropriate client ID and indomaret-payments component. Check seller and payer eligibility before rendering using IDR and the indomaret eligibility key. The payer must be in Indonesia. Use testBuyerCountry only in the sandbox and remove it for live checkout. The SDK hosts the full-name field and button. The merchant collects email and phone, creates the Orders v2 order with payment_source.indomaret and ORDER_COMPLETE_ON_PAYMENT_APPROVAL, and starts the validated payment session in a pop-up. PayPal captures automatically when the payer pays in store. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Approval and CHECKOUT.ORDER.APPROVED leave payment pending. Fulfill exactly once only after server-side signature verification of PAYMENT.CAPTURE.COMPLETED using the registered webhook ID. A capture decline requires withholding fulfillment and requesting a new order. For an order decline, inspect most_recent_errors. The SDK guide separately documents CHECKOUT.PAYMENT-APPROVAL.REVERSED when PayPal misses the capture window, cancels and refunds the approved order. Notify the payer of that reversal. This does not establish merchant refund support for completed cash payments.

### 30. PayPal developer portal · Integrate Indomaret using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indomaret-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/indomaret/orders-v2-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 29, 31, 35, 39, 44, 45, 46, 47, 81, 83, 87, 88, 89, 90, 91, 95, 131, 137, 141, 143, 147, 148, 149, 181, 186, 191, 195, 201, 202, 203, 204

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Indomaret using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-indomaret-orders-v2-api]] → https://developer.paypal.com/indomaret/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled checkout without the JavaScript SDK, including server-side order creation, redirection for a payment code, automatic cash-payment capture and asynchronous confirmation. Refunds are unsupported.

**PASS**  For indomaret, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request Indomaret enablement approval. Partners must onboard sellers before accepting payments because progressive onboarding is unsupported. Obtain an access token, subscribe a server webhook listener and collect the Indonesian payer's full name, email and phone. Send POST /v2/checkout/orders with bearer authentication, JSON content and a unique PayPal-Request-Id per order for idempotency. Set intent to CAPTURE, processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the purchase amount currency to IDR and payment_source.indomaret with country_code ID, email, name.full_name and phone including country_code and national_number. Approval methods are optional. Missing required payer data can return 400. An unenrolled seller or missing processing_instruction can return 422. A successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect through the returned payer-action URL without constructing it yourself. PayPal displays the code and automatically captures when the payer pays cash in store. Approval or a browser return does not establish payment. Verify webhook signatures server-side using the registered listener ID and process only verified events. Match capture events through resource.supplementary_data.related_ids.order_id and order declines through resource.id. On PAYMENT.CAPTURE.COMPLETED, notify the payer and fulfill exactly once. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and request a new order. On CHECKOUT.ORDER.DECLINED, inspect most_recent_errors. A provider PAYMENT_DENIED response calls for another payment method. The guide instructs merchants to await the completion webhook and also permits rate-limited GET /v2/checkout/orders/{id} polling as a fallback for missed or delayed events. Confirm purchase_units[].payments.captures[].status is COMPLETED before fulfillment. The order status alone is insufficient.

## Positions 31–33

[Evidence and questions](queries/q31-33/9b26d0c8ce92/input.json) · [Reviewer answers](queries/q31-33/9b26d0c8ce92/answer.json)

### 31. PayPal developer portal · Indonesia Banks

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indonesia-banks.md) · [December evidence](../../../../raw/paypal-new/indonesia-banks-2026-12-26.md) · Lines 12, 16, 18, 20, 24, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 49, 50, 51, 55, 56, 57, 61, 65, 69, 70

**PASS**  Which December 26, 2026 PayPal portal route covers Indonesia Banks and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/indonesia-banks. Navigate through [[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-indonesia-banks]]. This overview covers Indonesia Banks ecommerce bank transfers, eligibility, payment states, automatic capture, settlement and limitations across the Orders v2 API and JavaScript SDK integrations.

**PASS**  Which buyer and seller locations, currency and refund conditions does the indonesia-banks overview specify, and what integration or eligibility limits apply?

Payers must be in Indonesia (ID). Eligible sellers are in the 26 EU countries excluding Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. The definitive list is on line 29. Orders use IDR, with USD settlement three days after the transaction (T+3). Required payer information includes country code, email, full name and phone number. The method requires CAPTURE intent and REDIRECT authentication. Each payer-initiated payment requires a new virtual account number paid through internet banking or a participating ATM. Later collection, vaulting, saved methods, one-click checkout and subscriptions are unavailable. PayPal captures automatically when the payer pays, without separate authorization and capture. PAYER_ACTION_REQUIRED means unpaid. The authoritative asynchronous outcomes are PAYMENT.CAPTURE.COMPLETED and PAYMENT.CAPTURE.DECLINED, independent of any return URL. Paid transactions are final. PayPal refunds, disputes and chargebacks are unsupported, so returns must be handled separately.

### 32. PayPal developer portal · Integrate Indonesia Banks using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indonesia-banks-js-sdk.md) · [December evidence](../../../../raw/paypal-new/indonesia-banks/js-sdk-2026-12-26.md) · Lines 7, 12, 15, 19, 25, 28, 29, 30, 31, 32, 33, 35, 39, 40, 44, 48, 55, 57, 65, 67, 69, 70, 72, 90, 105, 129, 132, 136, 163, 165, 169, 194, 198, 231, 235, 241, 242, 243, 244, 245, 251, 253, 254

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Indonesia Banks using the JavaScript SDK and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/indonesia-banks/js-sdk. Navigate through [[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-indonesia-banks-js-sdk]]. This is the JavaScript SDK v6 guide for PayPal-hosted checkout components, one-time Indonesia Banks payments, server-side Orders v2 creation and asynchronous webhook confirmation.

**PASS**  For indonesia-banks, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request enablement approval first. Partners must onboard sellers before accepting payments because progressive onboarding is unsupported. Use IDR for Indonesian payers. Load the v6 core SDK with the appropriate client ID and indonesiabanks-payments component. Check seller and payer eligibility before rendering using findEligibleMethods with IDR and isEligible("indonesia_banks"). The latter key also identifies the Orders v2 payment source. Use testBuyerCountry set to ID only in sandbox and remove it for live operation. The hosted field collects full name only. The merchant collects email and phone and supplies them with payer country ID through its server. Validate the field and start the popup in the same click handler, passing the unawaited createOrder() promise. Set processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal automatically captures when the payer pays the code through internet banking or an ATM. In onApprove, read the order without manually capturing or fulfilling. Manual capture returns HTTP 422 ORDER_COMPLETION_IN_PROGRESS. CHECKOUT.ORDER.APPROVED means pending. Verify webhook signatures server-side using the registered webhook ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. A capture decline requires a new order without fulfillment. For an order decline, inspect most_recent_errors. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal failed to capture within the unspecified capture window and canceled and refunded the approved order. Notify the payer. This automatic reversal does not establish merchant-initiated refund support.

### 33. PayPal developer portal · Integrate Indonesia Banks using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-indonesia-banks-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/indonesia-banks/orders-v2-api-2026-12-26.md) · Lines 11, 15, 21, 24, 25, 26, 27, 29, 33, 37, 42, 44, 45, 48, 49, 50, 51, 67, 80, 82, 86, 87, 88, 89, 90, 94, 130, 136, 140, 142, 146, 147, 148, 180, 185, 190, 194, 200, 201, 202, 203

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Indonesia Banks using the Orders v2 API and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/indonesia-banks/orders-v2-api. Navigate through [[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-indonesia-banks-orders-v2-api]]. This Orders v2 API guide covers merchant-controlled checkout without the JavaScript SDK, server-side order creation, payer redirection, automatic capture and asynchronous payment verification.

**PASS**  For indonesia-banks, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request enablement approval, complete partner seller onboarding before payment, obtain an access token and configure a subscribed webhook listener. Progressive onboarding is unsupported. For an Indonesian payer, POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id per order, CAPTURE intent, mandatory ORDER_COMPLETE_ON_PAYMENT_APPROVAL processing instruction and an IDR purchase-unit amount. Supply payment_source.indonesia_banks with country_code ID, email, name.full_name and phone containing country_code and national_number. Authentication methods are optional. A new successful request returns 201, while retrying with the same request ID returns 200. Both return PAYER_ACTION_REQUIRED, which does not establish payment. Save the order ID and redirect using the returned payer-action href without constructing it yourself. The payer obtains a code and pays through internet banking or a participating ATM. PayPal captures automatically. Approval or a browser return is insufficient for fulfillment. Verify webhook signatures server-side using the registered webhook ID, match capture events through resource.supplementary_data.related_ids.order_id and order declines through resource.id, and fulfill only once. PAYMENT.CAPTURE.COMPLETED confirms successful payment and capture. Notify the payer and release the goods or service. PAYMENT.CAPTURE.DECLINED requires withholding fulfillment and requesting a new order. For CHECKOUT.ORDER.DECLINED, inspect most_recent_errors. The guide explicitly permits rate-limited fallback polling through GET /v2/checkout/orders/{order_id} for missed or delayed webhooks. Confirm purchase_units[].payments.captures[].status is COMPLETED before fulfillment. Order status alone is insufficient. Missing required payer information can produce HTTP 400. An unenrolled seller, provider denial or missing processing instruction can produce HTTP 422. Complete onboarding, request another payment method or supply the required instruction respectively.

## Positions 34–36

[Evidence and questions](queries/q34-36/c79b6472101c/input.json) · [Reviewer answers](queries/q34-36/c79b6472101c/answer.json)

### 34. PayPal developer portal · Accept Jenius Pay payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-jenius-pay.md) · [December evidence](../../../../raw/paypal-new/jenius-pay-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 44, 45, 46, 48, 54, 56, 58, 60

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Jenius Pay payments and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-jenius-pay]] → https://developer.paypal.com/jenius-pay. The December 26, 2026 overview covers Bank BTPN’s prepaid digital wallet, eligibility, payment capabilities and the choice between Orders v2 redirects and a PayPal-rendered JavaScript SDK button. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the jenius-pay overview specify, and what integration or eligibility limits apply?

Buyers must be in Indonesia. The 33 eligible seller countries are all EU members except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Indonesia is excluded from the seller list. The exact list is at line 26. Ecommerce presentment and processing use IDR, with USD settlement at T+3. Refunds, disputes and vaulting are unsupported. Only CAPTURE intent is listed. Buyers authorize each push payment in the Jenius app using their Cashtag. Sellers cannot pull funds. Country code, email, full name and phone number are required. The server creates an Orders v2 order and checkout redirects through the returned payer-action link. PayPal captures automatically after approval. Fulfillment waits for PAYMENT.CAPTURE.COMPLETED. The buyer’s return alone does not establish success.

### 35. PayPal developer portal · Integrate Jenius Pay using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-jenius-pay-js-sdk.md) · [December evidence](../../../../raw/paypal-new/jenius-pay/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 23, 25, 30, 34, 41, 49, 51, 54, 55, 58, 69, 70, 87, 111, 112, 115, 119, 141, 145, 154, 156, 170, 174, 200, 208, 212, 213, 214, 215, 216, 222, 225, 226

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Jenius Pay using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-jenius-pay-js-sdk]] → https://developer.paypal.com/jenius-pay/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 eligibility checks, a PayPal-rendered Jenius Pay button, a hosted name field and one-time popup payments backed by server-side Orders v2 creation.

**PASS**  For jenius-pay, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Jenius Pay enablement approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept payments and convert them to its default currency. Load the v6 core SDK, initialize jeniuspay-payments and check findEligibleMethods with IDR and isEligible("jenius_pay") before rendering. Eligibility depends on seller onboarding, buyer country and currency. The sandbox uses testBuyerCountry set to ID. Live use requires the live SDK URL and client ID with that override removed. Collect email and phone separately from the hosted full name field. Validate the field and call start() directly from the button click with popup mode and the order creation promise. The server sets processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures and completes automatically on buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill idempotently only on a server-verified PAYMENT.CAPTURE.COMPLETED webhook and discard invalid signatures. The buyer may close the page before onApprove runs. Approval alone is insufficient. A declined order or capture does not authorize fulfillment. If an approved order is not captured in time, CHECKOUT.PAYMENT-APPROVAL.REVERSED indicates PayPal cancels it and refunds the buyer. This reversal is distinct from merchant-requested refunds.

### 36. PayPal developer portal · Integrate Jenius Pay using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-jenius-pay-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/jenius-pay/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 19, 20, 21, 22, 23, 25, 29, 33, 38, 40, 41, 43, 44, 49, 72, 110, 111, 112, 113, 114, 118, 120, 124, 126, 130, 131, 132, 164, 169, 174, 178, 185, 186, 187, 188

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Jenius Pay using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-jenius-pay-orders-v2-api]] → https://developer.paypal.com/jenius-pay/orders-v2-api. The December 26, 2026 Orders v2 guide covers merchant-built checkout, server-side order creation, buyer redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For jenius-pay, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers before accepting payments. Progressive onboarding is unsupported. Buyers must be in Indonesia and presentment and processing must use IDR. Subscribe to capture completion and decline webhooks. Send an authenticated POST to /v2/checkout/orders with PayPal-Request-Id, an IDR purchase amount, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL and payment_source.jenius_pay containing country_code ID, email, name.full_name and a phone object with country code and national number. experience_context is optional. The documented 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect using the returned payer-action URL without constructing it yourself. Jenius Pay captures automatically upon approval. Never issue a separate capture. Approval can occur after checkout closes. Verify webhook signatures server-side, discard invalid events and make fulfillment idempotent. Match capture completion or decline through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. On either decline, inform the buyer and offer another method. Inspect most_recent_errors for an order decline. While PAYER_ACTION_REQUIRED persists, wait without fulfilling. For late or missing webhooks, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Order-level COMPLETED alone can also represent a decline.

## Positions 37–39

[Evidence and questions](queries/q37-39/2ee398a7bfa1/input.json) · [Reviewer answers](queries/q37-39/2ee398a7bfa1/answer.json)

### 37. PayPal developer portal · Kredivo

[Source](../../../../wiki/sources/paypal/source-paypal-portal-kredivo.md) · [December evidence](../../../../raw/paypal-new/kredivo-2026-12-26.md) · Lines 12, 16, 18, 22, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 39, 47, 48, 49, 53, 54, 55, 59, 63, 67, 68

**PASS**  Which December 26, 2026 PayPal portal route covers Kredivo and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-kredivo]] → https://developer.paypal.com/kredivo. The December 26, 2026 overview covers Kredivo buy now, pay later financing for Indonesian ecommerce purchases, eligibility, settlement, payment states and the separate Orders v2 API and JavaScript SDK integration options.

**PASS**  Which buyer and seller locations, currency and refund conditions does the kredivo overview specify, and what integration or eligibility limits apply?

Payers must be in Indonesia (ID), subject to eligibility and affordability assessment. The 33 eligible seller countries comprise all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States (full list at line 27). Payments use IDR and settle in USD three days after the transaction (T+3). Country code, email, full name and phone are required. Only CAPTURE intent with redirect authentication is supported. The payer approves each push payment in Kredivo and PayPal automatically captures it upon approval. There is no separate authorization and capture step. Asynchronous PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DECLINED webhooks establish the result. A browser return is insufficient. Vaulting, subsequent merchant pulls, one-click checkout, saved methods and subscriptions are unavailable. The overview describes payments as final after approval, excludes disputes and chargebacks, and supports no refunds through PayPal. Returns must be handled outside Kredivo.

### 38. PayPal developer portal · Integrate Kredivo using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-kredivo-js-sdk.md) · [December evidence](../../../../raw/paypal-new/kredivo/js-sdk-2026-12-26.md) · Lines 6, 8, 11, 14, 18, 20, 24, 25, 27, 28, 29, 30, 36, 37, 45, 52, 61, 63, 65, 66, 68, 80, 86, 98, 122, 125, 129, 151, 155, 180, 184, 213, 217, 221, 223, 227, 228, 229, 230, 231, 239, 240

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Kredivo using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-kredivo-js-sdk]] → https://developer.paypal.com/kredivo/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 hosted checkout components, a one-time Kredivo popup payment session, server-side Orders v2 creation and webhook confirmation.

**PASS**  For kredivo, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard the seller before accepting payments. Progressive onboarding is unsupported. The payer must be in Indonesia and the order must use IDR. Initialize SDK v6 with kredivo-payments and check seller and payer eligibility using findEligibleMethods for IDR and isEligible("kredivo") before rendering. testBuyerCountry is sandbox-only. The hosted field collects only the full name. Collect email and phone separately for payment_source.kredivo. Validate the field and call start() in popup mode directly from the button click handler. The server creates the Orders v2 order with processing_instruction set to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically upon payer approval. In onApprove, retrieve the order and show payment in progress. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Neither onApprove nor CHECKOUT.ORDER.APPROVED permits fulfillment. Verify webhook signatures server-side using the registered webhook ID and fulfill exactly once on PAYMENT.CAPTURE.COMPLETED. A capture decline requires a new order. For an order decline, inspect most_recent_errors. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal missed the capture window, canceled and refunded the order. Notify the payer of that reversal. This automatic reversal does not establish merchant-initiated refund support.

### 39. PayPal developer portal · Integrate Kredivo using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-kredivo-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/kredivo/orders-v2-api-2026-12-26.md) · Lines 6, 11, 15, 17, 21, 22, 24, 25, 26, 28, 32, 36, 41, 43, 44, 46, 47, 78, 80, 84, 85, 86, 87, 88, 92, 128, 134, 138, 140, 144, 145, 146, 178, 183, 188, 192, 198, 199, 200, 201

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Kredivo using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-kredivo-orders-v2-api]] → https://developer.paypal.com/kredivo/orders-v2-api. The December 26, 2026 guide covers merchant-controlled server-side checkout using Orders v2, Kredivo approval by redirect, automatic capture and asynchronous payment confirmation. Browser-hosted SDK components have a separate guide. Refunds are unsupported.

**PASS**  For kredivo, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers before payment, including partner-managed sellers. Progressive onboarding is unavailable. Obtain an access token and subscribe a server webhook listener. For an Indonesian payer, POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id for each order, CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL as processing_instruction and an IDR purchase amount. Supply payment_source.kredivo with country_code ID, email, name.full_name and phone including country_code and national_number. Authentication methods are optional. A successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action URL. The payer approves financing in Kredivo and PayPal automatically captures the payment. The payer may never return, and a return alone proves nothing. Verify webhook signatures server-side with the registered webhook ID. Match capture events through resource.supplementary_data.related_ids.order_id. Fulfill idempotently on PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release the goods or service. PAYMENT.CAPTURE.DECLINED blocks fulfillment and requires a new order. Match CHECKOUT.ORDER.DECLINED through resource.id and inspect most_recent_errors. For a missed or delayed webhook only, the guide also permits rate-limited fallback polling with GET /v2/checkout/orders/{ORDER-ID}. Confirm purchase_units[].payments.captures[].status is COMPLETED before fulfillment. Order status alone is insufficient. Missing required payer data can produce 400. An unenrolled seller or missing processing_instruction produces 422. A provider PAYMENT_DENIED response calls for another payment method.

## Positions 40–42

[Evidence and questions](queries/q40-42/54f81eeb7646/input.json) · [Reviewer answers](queries/q40-42/54f81eeb7646/answer.json)

### 40. PayPal developer portal · Accept Latvia Banks payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-latvia-banks.md) · [December evidence](../../../../raw/paypal-new/latvia-banks-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 44, 45, 46, 48, 54, 56, 58, 60

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Latvia Banks payments and what is its scope?

The December 26, 2026 overview is https://developer.paypal.com/latvia-banks, reached through [[paypal-apm]] → [[source-paypal-portal-latvia-banks]]. It covers Latvia Banks ecommerce push payments, eligibility, settlement, payment confirmation and the choice between Orders v2 and the JavaScript SDK. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the latvia-banks overview specify, and what integration or eligibility limits apply?

Buyers must be in Latvia. Eligible sellers are in all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States (line 26). Presentment, processing and settlement use EUR, with settlement three days after the transaction. Refunds, disputes and vaulting are unsupported. Buyers authorize each immediate transfer through internet or mobile banking. Sellers cannot debit their accounts. Redirect authentication, CAPTURE intent, buyer country code and full name are required. Orders v2 uses server-created orders and the returned payer-action link. PayPal captures automatically after approval. Fulfill only after PAYMENT.CAPTURE.COMPLETED. The buyer's return does not confirm success. The SDK option checks eligibility, renders the button and starts payment.

### 41. PayPal developer portal · Integrate Latvia Banks using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-latvia-banks-js-sdk.md) · [December evidence](../../../../raw/paypal-new/latvia-banks/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 25, 27, 28, 32, 36, 43, 45, 53, 55, 58, 59, 62, 91, 115, 116, 121, 143, 147, 172, 176, 206, 210, 214, 215, 216, 217, 218, 224, 225, 226, 227, 228

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Latvia Banks using the JavaScript SDK and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/latvia-banks/js-sdk, reached through [[paypal-apm]] → [[source-paypal-portal-latvia-banks-js-sdk]]. It documents JavaScript SDK v6 for one-time Latvia Banks payments, SDK-rendered checkout controls, pop-up approval and server-side Orders v2 creation.

**PASS**  For latvia-banks, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request enablement and configure the seller's business account to accept payments and convert them to its default currency. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Load /web-sdk/v6/core with the latviabanks-payments component and check seller, buyer-country and EUR eligibility using findEligibleMethods and isEligible("latvia_banks") before rendering. Use testBuyerCountry LV only in sandbox and remove it when switching to live credentials and SDK URL. Create a one-time session, validate the hosted full-name field and call start() in the same click handler with popup presentation and the unawaited createOrder() promise. The server sets ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically on approval. Read the order in onApprove using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill only after PAYMENT.CAPTURE.COMPLETED or verified capture status COMPLETED. Buyer approval and order status COMPLETED are insufficient because a declined payment can also produce that order status. Webhooks cover early browser closure. An uncaptured approval can be reversed, in which case PayPal cancels the order and refunds the buyer.

### 42. PayPal developer portal · Integrate Latvia Banks using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-latvia-banks-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/latvia-banks/orders-v2-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 29, 31, 35, 39, 44, 46, 47, 49, 50, 54, 55, 61, 62, 64, 73, 95, 106, 107, 108, 112, 114, 118, 120, 124, 125, 126, 158, 163, 168, 172, 179, 180, 181, 182

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Latvia Banks using the Orders v2 API and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/latvia-banks/orders-v2-api, reached through [[paypal-apm]] → [[source-paypal-portal-latvia-banks-orders-v2-api]]. It covers merchant-built checkout pages using server-side Orders v2 requests, buyer redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For latvia-banks, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request Latvia Banks enablement, obtain an access token and subscribe to webhooks. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Buyers must be in Latvia and presentment and processing must use EUR. Send an authenticated POST /v2/checkout/orders with CAPTURE intent, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the EUR purchase amount and payment_source.latvia_banks containing country_code LV and name.full_name. The experience_context field is optional. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect to the returned payer-action href without constructing it yourself. PayPal captures automatically upon approval. Do not call capture separately. Approval can occur after checkout closes. Verify webhook signatures server-side using the registered webhook ID and process only verified events. Match capture events through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. Fulfill once on PAYMENT.CAPTURE.COMPLETED, notify the buyer and release the goods or service. For order or capture declines, notify the buyer and offer another method. While PAYER_ACTION_REQUIRED persists, wait without fulfilling. For late or missing webhooks, GET /v2/checkout/orders/{id}, respecting rate limits, and require purchase_units[0].payments.captures[0].status COMPLETED for the expected amount. Order status COMPLETED alone can also represent a decline.

## Positions 43–45

[Evidence and questions](queries/q43-45/3c0a8f5cdb63/input.json) · [Reviewer answers](queries/q43-45/3c0a8f5cdb63/answer.json)

### 43. PayPal developer portal · Accept LinkAja payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-linkaja.md) · [December evidence](../../../../raw/paypal-new/linkaja-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 39, 43, 46, 47, 48, 50, 56, 58, 60, 62

**PASS**  Which December 26, 2026 PayPal portal route covers Accept LinkAja payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-linkaja]] → https://developer.paypal.com/linkaja is the December 26, 2026 Accept LinkAja payments overview. It covers wallet eligibility, supported markets, currencies, payment capabilities, redirect approval and the choice between Orders v2 API and JavaScript SDK integrations. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the linkaja overview specify, and what integration or eligibility limits apply?

Buyers must be in Indonesia. Ecommerce sellers are supported in the 33 countries listed on line 26, comprising all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Presentment and processing require IDR, with USD settlement at T+5. LinkAja is a push wallet requiring individual buyer authorization by phone number, PIN and verification code. Sellers cannot pull funds. Redirect authentication, CAPTURE intent, buyer country code, email, full name and phone number are required. Seller-initiated refunds, disputes and vaulting are unsupported. PayPal refunds the buyer only when an approved order is not captured in time. The merchant server creates the order, the buyer approves through the payer-action redirect, and PayPal captures automatically. Fulfill after PAYMENT.CAPTURE.COMPLETED. The buyer's return alone does not confirm payment.

### 44. PayPal developer portal · Integrate LinkAja using JavaScript SDK v6

[Source](../../../../wiki/sources/paypal/source-paypal-portal-linkaja-js-sdk.md) · [December evidence](../../../../raw/paypal-new/linkaja/js-sdk-2026-12-26.md) · Lines 11, 14, 18, 20, 24, 27, 28, 29, 30, 34, 45, 47, 55, 57, 60, 61, 64, 96, 120, 124, 128, 155, 159, 184, 188, 214, 218, 222, 226, 227, 228, 229, 230, 236, 239, 240

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate LinkAja using JavaScript SDK v6 and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-linkaja-js-sdk]] → https://developer.paypal.com/linkaja/js-sdk is the December 26, 2026 JavaScript SDK v6 guide for PayPal-rendered LinkAja buttons, eligibility checks, one-time payment sessions and pop-up buyer approval backed by server-side Orders v2 creation.

**PASS**  For linkaja, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request LinkAja enablement approval. Partners must onboard sellers before payment because Progressive Onboarding is unsupported. Configure the business account to accept and convert payments and accept the alternative payment methods agreement. Load the v6 core SDK with the appropriate client ID and linkaja-payments component. Check seller onboarding, Indonesian buyer eligibility and IDR support before rendering. Remove sandbox-only testBuyerCountry in live. The SDK hosts only the full-name field. Collect email, phone country code and phone number separately and set the buyer country code to ID. Validate the field and start the pop-up directly from the button click. The server sets processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically on approval. In onApprove, read the order by ID. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill idempotently on a server-verified PAYMENT.CAPTURE.COMPLETED webhook and discard events that fail signature verification. CHECKOUT.ORDER.APPROVED confirms approval only, and the buyer can close checkout before onApprove runs. A declined capture is unsuccessful. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal canceled the uncaptured order and refunded the buyer.

### 45. PayPal developer portal · Integrate LinkAja using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-linkaja-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/linkaja/orders-v2-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 29, 31, 35, 39, 44, 46, 47, 49, 50, 55, 78, 105, 116, 117, 118, 119, 120, 124, 126, 130, 134, 135, 136, 168, 173, 178, 182, 188, 189, 190, 191, 192

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate LinkAja using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-linkaja-orders-v2-api]] → https://developer.paypal.com/linkaja/orders-v2-api is the December 26, 2026 Orders v2 API guide for merchant-built checkout, server-side LinkAja order creation, redirect approval, automatic capture and asynchronous payment confirmation.

**PASS**  For linkaja, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request LinkAja approval and onboard partner sellers before payment. Progressive Onboarding is unsupported. Buyers must be in Indonesia and presentment and processing must use IDR. Using an access token, POST /v2/checkout/orders with a PayPal-Request-Id, IDR purchase units, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL and payment_source.linkaja containing country_code ID, email, full name and phone country code and national number. The documented 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect to the returned payer-action href without constructing it yourself. PayPal automatically captures upon buyer approval. Do not call capture separately. Approval can occur after checkout closes. Match webhook resource.supplementary_data.related_ids.order_id to the saved order ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. While PAYER_ACTION_REQUIRED persists, wait and do not fulfill. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, notify the buyer and offer another payment method. Inspect most_recent_errors for an order decline. If a webhook is late or missing, retrieve GET /v2/checkout/orders/{id} within API rate limits. COMPLETED indicates successful payment. Webhooks remain the primary confirmation signal.

## Positions 46–48

[Evidence and questions](queries/q46-48/fda34ce39f62/input.json) · [Reviewer answers](queries/q46-48/fda34ce39f62/answer.json)

### 46. PayPal developer portal · Accept Lithuania Banks payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-lithuania-banks.md) · [December evidence](../../../../raw/paypal-new/lithuania-banks-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 43, 44, 45, 47, 55, 57, 59, 61

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Lithuania Banks payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-lithuania-banks]] → https://developer.paypal.com/lithuania-banks. The December 26, 2026 overview covers Lithuania Banks online push transfers, eligibility, capabilities, payment flow and the choice between Orders v2 API and JavaScript SDK integration. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the lithuania-banks overview specify, and what integration or eligibility limits apply?

Buyers must be in Lithuania. Eligible ecommerce sellers are in all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Presentment, processing and settlement use EUR, with T+3 settlement. Refunds, disputes and vaulting are unsupported. Buyers authorize each payment through redirected banking authentication. Merchants cannot pull funds and need the buyer's country code and full name. The payment intent is CAPTURE. Orders v2 supports server-created orders and buyer redirection. The JavaScript SDK checks eligibility, renders the button and starts payment. PayPal captures automatically after bank approval. Fulfill only after PAYMENT.CAPTURE.COMPLETED, since the buyer's return does not confirm payment.

### 47. PayPal developer portal · Integrate Lithuania Banks using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-lithuania-banks-js-sdk.md) · [December evidence](../../../../raw/paypal-new/lithuania-banks/js-sdk-2026-12-26.md) · Lines 7, 12, 15, 19, 23, 24, 26, 31, 42, 50, 52, 55, 56, 59, 71, 88, 112, 116, 120, 142, 146, 171, 175, 201, 209, 213, 214, 215, 216, 217, 219, 225, 229

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Lithuania Banks using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-lithuania-banks-js-sdk]] → https://developer.paypal.com/lithuania-banks/js-sdk. The December 26, 2026 JavaScript SDK v6 guide covers eligibility checks, hosted buyer-name collection, a one-time popup payment session, server-side Orders v2 creation and webhook-confirmed fulfillment.

**PASS**  For lithuania-banks, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Lithuania Banks approval with the LITHUANIA_BANKS capability and seller country, and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept and convert payments. Load SDK v6 core with the lithuaniabanks-payments component. Check seller eligibility, Lithuanian buyer location and EUR currency using findEligibleMethods and isEligible("lithuania_banks") before rendering. Use testBuyerCountry LT only in sandbox and switch to the live SDK URL and client ID for production. The SDK collects and sends the full name. Validate the hosted field and call start() directly from the button click handler with popup presentation and the createOrder() promise. The server creates a base Orders v2 order with ORDER_COMPLETE_ON_PAYMENT_APPROVAL and omits payment_source. PayPal captures automatically. In onApprove, read the order by ID. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Buyer approval alone is insufficient and the browser can close before the callback. Verify webhook signatures server-side using the registered webhook ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. A decline prevents fulfillment. CHECKOUT.PAYMENT-APPROVAL.REVERSED means capture did not occur in time and PayPal cancels the order and refunds the buyer.

### 48. PayPal developer portal · Integrate Lithuania Banks using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-lithuania-banks-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/lithuania-banks/orders-v2-api-2026-12-26.md) · Lines 11, 15, 19, 20, 21, 22, 23, 24, 30, 34, 39, 44, 45, 46, 50, 55, 56, 72, 105, 106, 107, 108, 112, 114, 118, 120, 124, 125, 126, 156, 161, 166, 170, 180

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Lithuania Banks using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-lithuania-banks-orders-v2-api]] → https://developer.paypal.com/lithuania-banks/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-built checkout, server-side Lithuania Banks order creation, bank redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For lithuania-banks, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Pre-onboard sellers for Lithuania Banks. Progressive onboarding is unsupported. Buyers must be in Lithuania and presentment and processing must use EUR. Subscribe to webhooks. The authenticated server sends POST /v2/checkout/orders with CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL processing instruction, EUR purchase units and payment_source.lithuania_banks containing country_code LT, the account holder's full name and both return and cancellation URLs. A successful 200 OK response with PAYER_ACTION_REQUIRED establishes only that approval is pending. Save the order ID and redirect using the returned payer-action URL without constructing it yourself. The buyer authenticates with the bank and may approve after closing checkout. PayPal captures automatically on approval. Do not call capture separately or fulfill based on the browser return. Verify webhook signatures server-side with the registered webhook ID. Match capture events through resource.supplementary_data.related_ids.order_id and order declines through resource.id. Fulfill once and notify the buyer on PAYMENT.CAPTURE.COMPLETED. For PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, inform the buyer and offer another method. If approval remains pending, wait without fulfilling. For missing or late webhooks, GET /v2/checkout/orders/{id} within rate limits and require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Order-level COMPLETED alone can also represent a decline.

## Positions 49–51

[Evidence and questions](queries/q49-51/772956ebe097/input.json) · [Reviewer answers](queries/q49-51/772956ebe097/answer.json)

### 49. PayPal developer portal · OVO

[Source](../../../../wiki/sources/paypal/source-paypal-portal-ovo.md) · [December evidence](../../../../raw/paypal-new/ovo-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 45, 46, 47, 51, 52, 53, 57, 61, 65, 66

**PASS**  Which December 26, 2026 PayPal portal route covers OVO and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-ovo]] → https://developer.paypal.com/ovo. The December 26, 2026 OVO overview covers wallet eligibility, ecommerce payment states, automatic capture, settlement and limitations across the Orders v2 API and JavaScript SDK integrations.

**PASS**  Which buyer and seller locations, currency and refund conditions does the ovo overview specify, and what integration or eligibility limits apply?

Payers must be in Indonesia (ID). The 33 eligible seller countries are all EU members except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Line 26 gives the exhaustive list. Orders require IDR and CAPTURE intent, with USD settlement three days after the transaction (T+3). Required payer details are country code, email, full name and phone number. OVO is a push payment method requiring separate off-site payer approval for every payment. PayPal captures automatically without a separate authorization and capture step. The authoritative asynchronous result is PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DECLINED. A return URL cannot establish success. Although the overview describes payment as final upon approval, capture can still fail. PayPal refunds, disputes and chargebacks are unsupported. Handle returns separately. Vaulting, later wallet debits, saved payment methods, one-click checkout and subscriptions are unavailable.

### 50. PayPal developer portal · Integrate OVO using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-ovo-js-sdk.md) · [December evidence](../../../../raw/paypal-new/ovo/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 24, 27, 28, 29, 30, 31, 32, 38, 39, 43, 54, 56, 64, 68, 69, 71, 83, 89, 128, 131, 135, 162, 164, 168, 193, 197, 230, 234, 240, 241, 242, 243, 244, 250, 252

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate OVO using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-ovo-js-sdk]] → https://developer.paypal.com/ovo/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 for one-time OVO payments using a PayPal-hosted name field and button, server-side Orders v2 creation and webhook confirmation.

**PASS**  For ovo, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request OVO enablement using the seller's country code. Partners must onboard sellers before accepting payments because progressive onboarding is unsupported. Use the v6 core SDK with the appropriate client ID and ovo-payments component. Check IDR eligibility with isEligible("ovo") before rendering. Eligibility depends on seller onboarding and an Indonesian payer. testBuyerCountry is sandbox-only and must be removed in live. The hosted field collects only the full name. Collect email and phone separately and supply them through payment_source.ovo with country_code ID. Create a one-time payment session, validate the field and start the popup in the same click handler with the unawaited createOrder() promise. The server sets ORDER_COMPLETE_ON_PAYMENT_APPROVAL so PayPal captures automatically. In onApprove, read the order without capturing or fulfilling. Manual capture produces 422 ORDER_COMPLETION_IN_PROGRESS. CHECKOUT.ORDER.APPROVED means pending. Fulfill exactly once only after server-side signature verification of PAYMENT.CAPTURE.COMPLETED using the registered webhook ID. For PAYMENT.CAPTURE.DECLINED, withhold fulfillment and request a new order. For CHECKOUT.ORDER.DECLINED, inspect most_recent_errors. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal missed the capture window, canceled and refunded the order. Notify the payer. The guide specifies no numerical capture window.

### 51. PayPal developer portal · Integrate OVO using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-ovo-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/ovo/orders-v2-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 29, 31, 35, 39, 44, 46, 47, 50, 51, 82, 84, 88, 89, 90, 91, 96, 132, 138, 142, 144, 148, 149, 150, 182, 187, 192, 196, 203, 204, 205

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate OVO using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-ovo-orders-v2-api]] → https://developer.paypal.com/ovo/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled checkout without the JavaScript SDK, server-side order creation, OVO approval redirects, automatic capture and asynchronous payment confirmation. Refunds are unsupported.

**PASS**  For ovo, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Request OVO enablement for the seller. Partners must complete seller onboarding before payment because progressive onboarding is unsupported. Obtain an access token and subscribe a server listener to webhooks. For an Indonesian payer, POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id per order, CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL and an IDR purchase amount. Supply payment_source.ovo with country_code ID, email, name.full_name and phone containing country_code and national_number. A new order returns 201 and a retry using the same request ID returns 200. Both return PAYER_ACTION_REQUIRED. Save the order ID and redirect to the returned payer-action href without constructing it yourself. The payer approves in OVO and PayPal captures automatically. A browser return does not confirm payment. Verify webhook signatures server-side using the registered listener ID and process fulfillment idempotently. Match capture events through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. The guide instructs merchants to wait for PAYMENT.CAPTURE.COMPLETED before confirming payment to the payer and releasing goods or services. It also documents rate-limited GET /v2/checkout/orders/{id} polling as a fallback for missed or delayed webhooks, requiring purchase_units[].payments.captures[].status to be COMPLETED. Order status alone is insufficient. For PAYMENT.CAPTURE.DECLINED, withhold fulfillment and request a new order. For CHECKOUT.ORDER.DECLINED, inspect most_recent_errors. A provider PAYMENT_DENIED response calls for another payment method.

## Positions 52–54

[Evidence and questions](queries/q52-54/d5a0a8387678/input.json) · [Reviewer answers](queries/q52-54/d5a0a8387678/answer.json)

### 52. PayPal developer portal · OxxoPay

[Source](../../../../wiki/sources/paypal/source-paypal-portal-oxxopay.md) · [December evidence](../../../../raw/paypal-new/oxxopay-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 34, 44, 45, 46, 50, 51, 52, 54, 58, 62, 68, 70, 71, 75, 76

[July comparison](../../../../raw/paypal-new/oxxo-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers OxxoPay and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/oxxopay. [[paypal-apm]] → [[source-paypal-portal-oxxopay]] covers OxxoPay ecommerce cash vouchers, eligibility, the checkout-to-capture lifecycle, refunds and limitations across the Orders v2 API and JavaScript SDK integrations.

**PASS**  Which buyer and seller locations, currency and refund conditions does the oxxopay overview specify, and what integration or eligibility limits apply?

Payers must be in Mexico. Sellers may be in Australia, Canada, Mexico or the United States. Orders require MXN 1.00–10,000.00, one purchase unit and CAPTURE intent. Contact the account manager before integration and onboard sellers before acceptance. Progressive onboarding is unsupported. Each payer-initiated payment requires a new voucher. Vaulting, saved methods, one-click checkout, subscriptions and subsequent merchant-initiated pulls are unavailable. PAYER_ACTION_REQUIRED means unpaid. PayPal automatically captures upon cash payment at OXXO, without separate authorization or merchant capture. The payer does not return. PAYMENT.CAPTURE.COMPLETED confirms success and PAYMENT.CAPTURE.DECLINED signals failure. Vouchers default to five days, and expiry requires a new order. Settlement is T+7. Full, partial and multiple refunds are available within 365 days of capture through a manual account-manager process requiring the payer's name and bank details for anti-money-laundering checks. Native refunds, disputes and chargebacks are unsupported. The July /oxxo guide is a distinct route and does not govern these conditions.

### 53. PayPal developer portal · Integrate OxxoPay using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-oxxopay-js-sdk.md) · [December evidence](../../../../raw/paypal-new/oxxopay/js-sdk-2026-12-26.md) · Lines 12, 15, 19, 21, 25, 27, 28, 30, 31, 32, 33, 39, 40, 41, 49, 56, 62, 68, 72, 84, 85, 90, 109, 127, 129, 133, 159, 161, 165, 201, 205, 238, 242, 244, 248, 249, 250, 251, 252, 260

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate OxxoPay using the JavaScript SDK and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/oxxopay/js-sdk. [[paypal-apm]] → [[source-paypal-portal-oxxopay-js-sdk]] covers PayPal-hosted OxxoPay checkout fields and button using JavaScript SDK v6, server-side Orders v2 creation and asynchronous cash-payment confirmation by webhook.

**PASS**  For oxxopay, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Contact the account manager first and onboard sellers before acceptance. Progressive onboarding is unsupported. Require a payer in Mexico and one purchase unit for MXN 1.00–10,000.00. Load /web-sdk/v6/core, initialize with the client ID and oxxopay-payments component, then check seller and payer eligibility using findEligibleMethods with MXN and isEligible("oxxo_pay") before rendering. testBuyerCountry is sandbox-only. Use createOxxopayOneTimePaymentSession, hosted full-name and email fields, a merchant-provided expiry field and the popup button flow. The server uses payment_source.oxxo and ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically when the payer pays cash at OXXO, potentially five days after checkout. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. onApprove and CHECKOUT.ORDER.APPROVED establish voucher issuance only. Read the order and explain payment instructions without fulfilling. The payer does not return. Verify webhook signatures server-side using the registered webhook ID and fulfill exactly once only on PAYMENT.CAPTURE.COMPLETED. PAYMENT.CAPTURE.DECLINED requires a new order without fulfillment. The event table describes CHECKOUT.ORDER.DECLINED and CHECKOUT.PAYMENT-APPROVAL.REVERSED as cancellation and refund after the capture window expires, although the subscription list omits CHECKOUT.ORDER.DECLINED.

### 54. PayPal developer portal · Integrate OxxoPay using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-oxxopay-orders-api.md) · [December evidence](../../../../raw/paypal-new/oxxopay/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 23, 24, 26, 27, 28, 29, 30, 32, 36, 40, 45, 47, 48, 76, 78, 82, 83, 84, 85, 89, 120, 126, 130, 132, 136, 137, 138, 170, 173, 178, 182, 188, 189, 190, 191, 192

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate OxxoPay using the Orders v2 API and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/oxxopay/orders-api. [[paypal-apm]] → [[source-paypal-portal-oxxopay-orders-api]] covers merchant-controlled checkout using the server-side Orders v2 API, barcode voucher presentation and webhook-confirmed cash capture. Browser-hosted SDK components have a separate guide. This API guide excludes refunds.

**PASS**  For oxxopay, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Contact the account manager before integrating, onboard sellers before acceptance and obtain an access token. Progressive onboarding is unsupported. Collect the Mexican payer's full name and email. POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id, CAPTURE intent, processing_instruction set to ORDER_COMPLETE_ON_PAYMENT_APPROVAL, payment_source.oxxo containing country_code MX, name and email, and one purchase unit for MXN 1.00–10,000.00. Optional expiry_date uses YYYY-MM-DD within five days of the order and defaults to five days. Invalid expiry, multiple purchase units, an unenrolled seller or missing processing instruction produce 422 errors. A successful creation returns 201 and PAYER_ACTION_REQUIRED. A retry with the same request ID returns 200 and the original order. Save its ID and returned payer-action URL. Explain payment before redirecting to that URL. PayPal displays and emails the barcode voucher. The payer does not return and can pay cash at OXXO up to five days later. PayPal auto-captures upon payment. Verify webhook signatures server-side using the registered webhook ID and match resource.supplementary_data.related_ids.order_id. Fulfill once and notify the payer only after PAYMENT.CAPTURE.COMPLETED. PAYMENT.CAPTURE.DECLINED means no fulfillment and a new order is required. For CHECKOUT.ORDER.DECLINED inspect most_recent_errors. If webhooks are missed or delayed, use rate-limited GET /v2/checkout/orders/{id} as a fallback and inspect purchase_units[].payments.captures[].status. An order can be COMPLETED while capture remains PENDING, so order completion alone never establishes payment.

## Positions 55–57

[Evidence and questions](queries/q55-57/871a1a80160f/input.json) · [Reviewer answers](queries/q55-57/871a1a80160f/answer.json)

### 55. PayPal developer portal · Pay Upon Invoice with Ratepay

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pay-upon-invoice.md) · [December evidence](../../../../raw/paypal-new/pay-upon-invoice-2026-12-26.md) · Lines 11, 15, 17, 19, 23, 27, 31, 33, 35, 37, 39, 41, 47, 51, 55, 57, 58, 59, 61, 65, 67, 69, 71, 75, 77, 79, 81, 83, 85, 91, 93, 95, 101, 107, 110, 113, 114, 120, 122, 126, 130, 132, 136, 138, 142, 144, 146

[July comparison](../../../../raw/paypal-new/ratepay-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Pay Upon Invoice with Ratepay and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pay-upon-invoice]] → https://developer.paypal.com/pay-upon-invoice. The December 26, 2026 overview covers Rechnungskauf mit Ratepay, a German deferred-payment method for approved German B2C merchants and German buyers. Buyers can receive and inspect physical goods before paying Ratepay by bank transfer without a PayPal account. Transactions range from EUR 5 to EUR 2,500, with refunds within 180 days. Merchants must accept the terms and obtain approval. PayPal requests a valid VAT ID and collects additional applicable VAT on its fees without one. Digital and virtual goods, vouchers and transactions outside PayPal’s Acceptable Use Policy are excluded.

**PASS**  How do the November 2026 changes affect eligibility, and what is required for delivery and payment?

Before November 20, 2026, the standard buyer term was 30 days. Under the guide’s CCD2 changes, SMEs retain 30 days and large enterprises can continue only with a 14-day term enabled in coordination with PayPal. Earlier orders retain 30 days. The guide classifies a business as outside the SME category if annual revenue exceeds EUR 50 million, assets exceed EUR 43 million or employees exceed 250. Merchants must assess their entire business, including offline channels and applicable linked and partner enterprises. Large enterprises and uncertain merchants must contact PayPal for configuration before cutover. PayPal and Ratepay update their invoice and email instructions, while merchants must update all buyer-facing communications. Incorrect SME classification breaches applicable law and the PayPal agreement, risks customer liability and entails indemnification of PayPal. Display the applicable due date matching Ratepay’s invoice at payment selection and the prescribed legal notice near Buy Now before transmitting buyer information. Ratepay assesses risk and sends instructions or rejection. The overview describes immediate merchant funding upon successful checkout. Ship within seven days of the transaction, explicitly seven calendar days for simplified integrations. Send the carrier and tracking ID to PayPal immediately upon shipment through the transaction details page or Add Tracking API with notify_buyer=false. Retain shipment and delivery proof for at least 180 days from order placement. Answer Ratepay disputes through PayPal’s Resolution Center or Disputes API within 10 business days with the required evidence or risk automatic reversal, which also applies to missing requested proof. Invoice the buyer using transaction-specific payment instructions and reference. The buyer pays only Ratepay by bank transfer by the applicable due date. Ratepay handles collection and charges late buyers dunning fees.

### 56. PayPal developer portal · Integrate Pay Upon Invoice

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pay-upon-invoice-integrate.md) · [December evidence](../../../../raw/paypal-new/pay-upon-invoice/integrate-2026-12-26.md) · Lines 11, 14, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 40, 41, 43, 57, 61, 65, 77, 82, 83, 150, 167, 169, 172, 175, 178, 179, 190, 191, 193, 195, 202, 237, 238, 240, 320, 396, 402, 405, 437, 439, 441, 596, 600, 601, 602, 606, 771, 775, 853, 869, 870, 879, 880, 897, 899, 901, 905, 909, 910

[July comparison](../../../../raw/paypal-new/ratepay/integrate-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Pay Upon Invoice and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pay-upon-invoice-integrate]] → https://developer.paypal.com/pay-upon-invoice/integrate. The December 26, 2026 JavaScript SDK v5 and Orders v2 guide covers integrating Pay Upon Invoice with Ratepay, including merchant enablement, checkout disclosures, buyer risk assessment, order creation, asynchronous capture confirmation, invoicing, rejection handling and sandbox testing. Only PHYSICAL_GOODS qualify. Misclassification can cause reversal.

**PASS**  How should a merchant handle approval, review and rejection, and which event permits shipment?

Request merchant approval separately for sandbox and live, configure the business account to accept and convert incoming currency, and subscribe to all three capture-result webhooks. Collect the required buyer information including birth date, integrate FraudNet for Ratepay’s credit and risk checks, and present the prescribed English or German legal notice through the legal component or supplied text. Create an Orders v2 order with payment_source.pay_upon_invoice, intent=CAPTURE and processing_instruction=ORDER_COMPLETE_ON_PAYMENT_APPROVAL. The written instructions permit only de-DE for Ratepay’s payment-instruction email despite en-DE in both examples. HTTP 201 with an order ID indicates successful Ratepay risk assessment and payment approval. For PENDING_APPROVAL, tell the buyer checkout is complete and await the potentially delayed capture result. The guide documents no separate manual review procedure. PAYMENT.CAPTURE.COMPLETED is the successful-capture signal to use before shipment. The guide does not expressly define a separate shipment authorization event. PAYMENT.CAPTURE.DENIED and CHECKOUT.PAYMENT-APPROVAL.REVERSED indicate failure and do not establish permission to ship. Match capture events against resource.supplementary_data.related_ids.order_id and reversals against resource.order_id. If a webhook is missed, use Orders v2 Show order details within rate limits and verify both the order and capture are COMPLETED. Notify the buyer offline of the outcome. After successful capture, retrieve the transaction-specific deposit bank details and payment reference and invoice the buyer to pay Ratepay using that reference. For HTTP 422, inspect issue and description. Display Ratepay’s mandated localized messages for PAYMENT_SOURCE_INFO_CANNOT_BE_VERIFIED and PAYMENT_SOURCE_DECLINED_BY_PROCESSOR, including the privacy and contact links. Correct unverifiable details and create a new order. A processor decline means the selected method is unavailable following automated processing. PUI_DUPLICATE_ORDER means the same payload already succeeded recently, so wait a few seconds before attempting a genuinely new order.

### 57. PayPal developer portal · Integrate FraudNet for Pay Upon Invoice

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pay-upon-invoice-fraudnet.md) · [December evidence](../../../../raw/paypal-new/pay-upon-invoice/fraudnet-2026-12-26.md) · Lines 11, 15, 17, 19, 23, 31, 32, 36, 40, 44, 48, 56, 57, 63, 65, 71, 73, 77, 80, 82, 83, 84, 93, 96, 116, 120, 121, 122, 128, 129, 130, 131, 132, 138, 142, 143, 144, 155, 157, 159

[July comparison](../../../../raw/paypal-new/ratepay/fraudnet-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate FraudNet for Pay Upon Invoice and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pay-upon-invoice-fraudnet]] → https://developer.paypal.com/pay-upon-invoice/fraudnet. The December 26, 2026 guide covers PayPal’s browser-based FraudNet integration for Pay Upon Invoice checkout, including JavaScript configuration and loading, independent noscript collection, correlation with Orders v2 Create order and Content Security Policy requirements. FraudNet sends browser data to PayPal Risk Services for risk assessment and authentication. The page specifies no separate FraudNet SDK version.

**PASS**  How do the FraudNet browser parameters relate to the server request, and when does the noscript fallback run?

Embed both snippets at checkout. Both require f, a unique random identifier for the current transaction or session, and s, a unique source website identifier for each page. Each is limited to 32 characters. Construct s as <merchant_id>_<page_id>, using the PayPal Merchant ID and the applicable page identifier such as checkout-page. Send exactly the same f value in the PAYPAL-CLIENT-METADATA-ID HTTP header of the server-side Orders v2 Create order request. The guide specifies no corresponding header for s. Set JavaScript sandbox=true for sandbox and omit it or set false for live payments. The detailed instructions require the specified fncls key on the application/json configuration script so FraudNet can locate its parameters, although the earlier attribute table associates it with the loader. Load FraudNet after configuration. The independent noscript image request carries f and s with js=0 and r=1 and renders only when JavaScript is disabled. The guide does not describe it as a fallback for a failed JavaScript download when scripting remains enabled. If CSP is used, allow the documented PayPal image, frame and script origins. For selectively permitted inline scripts, use a hash or a fresh random nonce per page load and avoid static nonces.

## Positions 58–60

[Evidence and questions](queries/q58-60/635d33b12fd7/input.json) · [Reviewer answers](queries/q58-60/635d33b12fd7/answer.json)

### 58. PayPal developer portal · PaysafeCard

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysafecard.md) · [December evidence](../../../../raw/paypal-new/paysafecard-2026-12-26.md) · Lines 12, 16, 18, 22, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 40, 48, 49, 50, 51, 59, 60, 61, 65, 66, 70, 74, 75

**PASS**  Which December 26, 2026 PayPal portal route covers PaysafeCard and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysafecard]] → https://developer.paypal.com/paysafecard. The December 26, 2026 overview covers prepaid PIN ecommerce payments, eligibility, participant responsibilities, approval, capture, settlement and refunds for Orders v2 API and JavaScript SDK integrations.

**PASS**  Which buyer and seller locations, currency and refund conditions does the paysafecard overview specify, and what integration or eligibility limits apply?

Buyers must be in one of the 37 countries listed at line 40. Sellers must be in Australia, Canada, Mexico or the United States. The United States is a seller market but is absent from the buyer list. Supported currencies are AUD, CAD, CHF, EUR, GBP, NOK, PLN, RON, SEK and USD. Settlement takes three days after the transaction. Full, partial and multiple refunds are supported within 45 days of capture using the capture's refund link. This is a CAPTURE-only redirect payment. The payer approves each payment in PaysafeCard, which authenticates the payer and records approval. PayPal captures automatically without separate authorization. Vaulting, saved payment methods, one-click checkout and later collection are unavailable. Approval can occur after checkout closes. Fulfill only after PAYMENT.CAPTURE.COMPLETED confirms capture. A browser return is insufficient and PAYMENT.CAPTURE.DECLINED means failure.

### 59. PayPal developer portal · Integrate PaysafeCard using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysafecard-js-sdk.md) · [December evidence](../../../../raw/paypal-new/paysafecard/js-sdk-2026-12-26.md) · Lines 7, 8, 11, 14, 18, 24, 27, 28, 29, 30, 31, 39, 46, 48, 56, 58, 60, 63, 92, 116, 117, 122, 144, 148, 173, 177, 192, 194, 200, 203, 205, 224, 228, 230, 234, 235, 236, 237, 238, 244, 246

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate PaysafeCard using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysafecard-js-sdk]] → https://developer.paypal.com/paysafecard/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time checkout with a PayPal-hosted full-name field, PaysafeCard button, approval pop-up, server-created Orders v2 order and webhook confirmation.

**PASS**  For paysafecard, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request seller enablement, obtain sandbox credentials, provide server endpoints for creating and reading orders, use a supported currency and subscribe to webhooks. Partners must onboard sellers before payment. Progressive onboarding is unsupported. Load /web-sdk/v6/core with the paysafecard-payments component and check seller-account and payer-country eligibility using findEligibleMethods and isEligible("paysafecard") before rendering. Sandbox testing uses testBuyerCountry DE. Switch to the live script and client ID and remove that override for production. Create a one-time session, validate the hosted field and start the pop-up in the same click handler with the unawaited createOrder() promise and no intervening asynchronous calls. The server sets processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures on payer approval. In onApprove, read the order instead of capturing again, which returns 422 ORDER_COMPLETION_IN_PROGRESS. Show success only when purchase units exist, every unit has captures and every capture is COMPLETED. DECLINED or FAILED indicates failure. Otherwise show pending and wait. Fulfill idempotently on PAYMENT.CAPTURE.COMPLETED after server-side signature verification with the registered webhook ID. Approval alone is insufficient and can occur after checkout closes. Never fulfill a declined order or capture. If the capture window expires without capture, PayPal cancels and refunds the approved order and sends CHECKOUT.PAYMENT-APPROVAL.REVERSED.

### 60. PayPal developer portal · Integrate PaysafeCard using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysafecard-orders-api.md) · [December evidence](../../../../raw/paypal-new/paysafecard/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 24, 25, 26, 27, 28, 32, 36, 41, 43, 44, 74, 76, 80, 81, 82, 86, 117, 119, 123, 125, 127, 131, 132, 133, 165, 168, 173, 177, 183, 184, 185, 186

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate PaysafeCard using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysafecard-orders-api]] → https://developer.paypal.com/paysafecard/orders-api. The December 26, 2026 Orders v2 API guide covers server-controlled checkout, order creation, payer redirection, automatic capture and asynchronous payment confirmation. Browser SDK rendering and refunds are outside this guide's scope.

**PASS**  For paysafecard, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Obtain seller enablement, sandbox credentials and an access token, check payer-country and currency eligibility and subscribe to webhooks. Partners must onboard sellers before accepting payments. Progressive onboarding is unsupported. POST /v2/checkout/orders with bearer authentication, a unique PayPal-Request-Id, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the purchase-unit amount and supported currency, and payment_source.paysafecard containing the payer's required two-letter country_code and name.full_name. Authentication methods are optional. A new order returns 201 Created and has PAYER_ACTION_REQUIRED while awaiting approval. A same-request-ID retry returns 200 OK with the current status, which may have changed. Save the order ID and redirect only when necessary using the returned payer-action href. PayPal automatically captures when the payer approves in PaysafeCard, potentially after checkout closes. The browser return is only a hint. Verify webhook signatures server-side using the registered listener ID and process fulfillment idempotently. Match capture events through resource.supplementary_data.related_ids.order_id and order declines through resource.id. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release the goods or service once. Never fulfill PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED. Offer retry or another payment method. If a webhook is delayed or missed, use rate-limited GET /v2/checkout/orders/{id} polling only as a fallback. Require purchase_units[0].payments.captures[0].status to be COMPLETED for the expected amount. Order-level COMPLETED alone can also represent a decline.

The source correctly qualifies line 123's blanket PAYER_ACTION_REQUIRED statement using line 86, which explicitly distinguishes new orders awaiting approval from retries returning current status.

## Positions 61–63

[Evidence and questions](queries/q61-63/394f4eb92ecd/input.json) · [Reviewer answers](queries/q61-63/394f4eb92ecd/answer.json)

### 61. PayPal developer portal · Paysera

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysera.md) · [December evidence](../../../../raw/paypal-new/paysera-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 39, 43, 51, 52, 53, 57, 58, 62, 66, 67

**PASS**  Which December 26, 2026 PayPal portal route covers Paysera and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysera]] → https://developer.paypal.com/paysera. The December 26, 2026 Paysera overview covers wallet eligibility, checkout, payer approval, automatic capture and webhook-confirmed fulfillment through PayPal. Orders v2 and JavaScript SDK integrations have separate guides.

**PASS**  Which buyer and seller locations, currency and refund conditions does the paysera overview specify, and what integration or eligibility limits apply?

Eligible buyers are in Estonia (EE), Latvia (LV) or Lithuania (LT). Eligible sellers are in 33 countries, comprising all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. The complete list is on line 39. Ecommerce payments require EUR and CAPTURE intent, with T+3 settlement. PayPal automatically captures upon payer approval without a separate authorization step. Vaulting, saved payment methods, one-click checkout, refunds and disputes are unsupported. Completed payments cannot be reversed through PayPal, so returns must be handled outside Paysera. Fulfill on PAYMENT.CAPTURE.COMPLETED because approval can occur after checkout closes. A browser return is insufficient, and PAYMENT.CAPTURE.DECLINED indicates failure.

### 62. PayPal developer portal · Integrate Paysera using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysera-js-sdk.md) · [December evidence](../../../../raw/paypal-new/paysera/js-sdk-2026-12-26.md) · Lines 11, 14, 18, 20, 24, 25, 26, 27, 28, 29, 37, 44, 50, 52, 54, 56, 59, 69, 72, 89, 118, 119, 122, 126, 148, 152, 177, 181, 195, 196, 197, 198, 203, 224, 226, 230, 231, 232, 233, 234, 240, 242

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Paysera using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysera-js-sdk]] → https://developer.paypal.com/paysera/js-sdk. The December 26, 2026 JavaScript SDK v6 guide covers PayPal-hosted Paysera fields and button, one-time payment sessions, server-side Orders v2 creation and webhook confirmation.

**PASS**  For paysera, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard sellers before accepting payments, including partner-managed sellers. Progressive onboarding is unsupported. Obtain sandbox credentials and implement server endpoints for order creation and retrieval. Load v6 core, initialize with a browser-safe client ID and paysera-payments, then check seller and payer eligibility using findEligibleMethods for EUR and isEligible("paysera") before rendering. Buyers must be in EE, LV or LT. Remove sandbox-only testBuyerCountry before going live. The SDK submits hosted name and email fields at start(), so omit them from the server's create-order request. Validate and start the popup directly from the button click. The server sets ORDER_COMPLETE_ON_PAYMENT_APPROVAL and PayPal captures upon approval. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. In onApprove, retrieve the order and show success only when purchase units exist, every unit has captures and every capture is COMPLETED. Otherwise show pending. Fulfill idempotently only on a server-verified PAYMENT.CAPTURE.COMPLETED webhook, using the registered webhook ID to verify signatures. Approval can arrive after checkout closes. CHECKOUT.ORDER.APPROVED alone does not establish capture. Never fulfill order or capture declines. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal missed the capture window and canceled and refunded the approved order. Notify the payer of that reversal. This is distinct from merchant refunds of completed payments.

### 63. PayPal developer portal · Integrate Paysera using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-paysera-orders-api.md) · [December evidence](../../../../raw/paypal-new/paysera/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 22, 23, 24, 25, 29, 33, 38, 40, 41, 43, 44, 46, 47, 73, 74, 75, 81, 82, 83, 87, 117, 119, 123, 125, 129, 130, 131, 163, 166, 171, 175, 181, 182, 183, 184

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Paysera using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-paysera-orders-api]] → https://developer.paypal.com/paysera/orders-api. The December 26, 2026 Orders v2 guide covers merchant-controlled server-side Paysera checkout, order creation, payer redirection, automatic capture and webhook confirmation. Browser-hosted SDK components have a separate guide. Refunds are unsupported.

**PASS**  For paysera, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Pre-onboard sellers, including partner-managed sellers. Progressive onboarding is unsupported. Obtain sandbox credentials and an access token, configure a webhook listener and accept EUR from buyers in EE, LV or LT. Send an authenticated POST to /v2/checkout/orders with a unique PayPal-Request-Id per order for idempotency, CAPTURE intent, processing_instruction set to ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the EUR purchase amount and payment_source.paysera containing required country_code, email and full name. The sample includes return and cancel URLs. Successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action URL. The payer approves in Paysera and PayPal automatically captures, potentially after checkout closes. Browser return does not confirm payment. Verify webhook signatures server-side with the registered webhook ID before processing. Match capture events through resource.supplementary_data.related_ids.order_id and CHECKOUT.ORDER.DECLINED through resource.id. On verified PAYMENT.CAPTURE.COMPLETED, notify the payer and release goods or services exactly once. For CHECKOUT.ORDER.DECLINED or PAYMENT.CAPTURE.DECLINED, withhold fulfillment and request a retry or another payment method. If webhooks are delayed or missed, GET /v2/checkout/orders/{id} only as a rate-limited fallback. An order marked COMPLETED can contain a declined payment, so verify every purchase unit contains captures and every capture is COMPLETED before treating payment as successful.

## Positions 64–66

[Evidence and questions](queries/q64-66/3c7e558b28c8/input.json) · [Reviewer answers](queries/q64-66/3c7e558b28c8/answer.json)

### 64. PayPal developer portal · PayU

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payu.md) · [December evidence](../../../../raw/paypal-new/payu-2026-12-26.md) · Lines 11, 15, 17, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 40, 44, 52, 53, 54, 58, 59, 63, 64

**PASS**  Which December 26, 2026 PayPal portal route covers PayU and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-payu]] → https://developer.paypal.com/payu. The December 26, 2026 overview covers PayU ecommerce bank redirects, eligibility, payment states and automatic capture through Orders v2 or the JavaScript SDK. Each integration has a separate implementation guide.

**PASS**  Which buyer and seller locations, currency and refund conditions does the payu overview specify, and what integration or eligibility limits apply?

Payers must be in Czechia (CZ) or Poland (PL). Sellers must be in one of the 33 countries enumerated on line 40, covering all EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Supported currencies are CZK and PLN. Settlement is T+3. Full, partial and multiple refunds are supported within 365 days of capture. Sellers must complete onboarding before accepting payments. Progressive onboarding, disputes, vaulting, saved payment methods, one-click checkout and subsequent merchant-initiated pulls are unsupported. Only CAPTURE intent is supported. The payer approves each payment and PayPal captures automatically, without separate authorization and capture. PAYER_ACTION_REQUIRED indicates outstanding approval. Approval can occur after checkout closes. Fulfill on PAYMENT.CAPTURE.COMPLETED, withhold fulfillment on PAYMENT.CAPTURE.DECLINED and never rely on the browser return alone.

### 65. PayPal developer portal · Integrate PayU using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payu-js-sdk.md) · [December evidence](../../../../raw/paypal-new/payu/js-sdk-2026-12-26.md) · Lines 6, 11, 14, 18, 20, 24, 25, 26, 27, 28, 36, 43, 49, 51, 55, 58, 68, 69, 70, 71, 87, 111, 112, 117, 139, 143, 152, 154, 155, 156, 168, 172, 187, 189, 194, 213, 217, 219, 223, 224, 225, 226, 232, 234

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate PayU using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-payu-js-sdk]] → https://developer.paypal.com/payu/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time PayU checkout, including the hosted name field, payment button, approval popup, server-created Orders v2 order and webhook confirmation.

**PASS**  For payu, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard sellers before payment, including partner-managed sellers. Progressive onboarding is unsupported. Payers must be in Poland or Czechia and orders must use PLN or CZK. Configure server endpoints for order creation and retrieval. Load /web-sdk/v6/core, initialize with the browser-safe client ID and payu-payments component, and check findEligibleMethods for the order currency and isEligible("payu") before rendering. Use testBuyerCountry with PL or CZ only in sandbox. Create a createPayuOneTimePaymentSession, mount the hosted name field, validate it and call start() directly from the button click with popup presentation and the createOrder() promise. The server sets ORDER_COMPLETE_ON_PAYMENT_APPROVAL so PayPal captures automatically on payer approval. In onApprove, retrieve the order using data.orderId. Manual capture returns HTTP 422 ORDER_COMPLETION_IN_PROGRESS. Show success only if purchase units exist, each has captures and every capture is COMPLETED. Otherwise show pending and await the webhook. Approval can occur after checkout closes. Verify webhook signatures server-side using the registered listener ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED alone is insufficient. PAYMENT.CAPTURE.DECLINED means no fulfillment and the payer should retry or choose another method. CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal missed the capture window, canceled and refunded the order, and the payer should be informed.

### 66. PayPal developer portal · Integrate PayU using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payu-orders-api.md) · [December evidence](../../../../raw/paypal-new/payu/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 22, 23, 24, 25, 26, 30, 34, 39, 41, 42, 44, 45, 47, 48, 73, 74, 75, 81, 82, 86, 115, 117, 121, 123, 127, 128, 160, 163, 168, 172, 178, 179, 180, 181

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate PayU using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-payu-orders-api]] → https://developer.paypal.com/payu/orders-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled server checkout, PayU order creation, payer redirection, automatic capture and asynchronous payment confirmation. Browser SDK rendering has a separate guide. Refunds are outside this guide's scope.

**PASS**  For payu, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers for PayU before accepting payments, including partner-managed sellers. Progressive onboarding is unsupported. Obtain sandbox credentials and an access token, configure a webhook receiver and subscribe to capture completion and decline. Collect the account holder's full name. POST /v2/checkout/orders with bearer authentication and a unique PayPal-Request-Id per order for idempotency. Set intent to CAPTURE and processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. Supply payment_source.payu.country_code (PL or CZ), payment_source.payu.name and the purchase-unit amount in PLN or CZK. The example includes return and cancellation URLs. A successful creation returns PAYER_ACTION_REQUIRED. Save the order ID and redirect to the returned payer-action URL without constructing it yourself. The payer authenticates and approves in PayU, potentially after checkout closes. PayPal captures automatically on approval. The browser return does not establish payment success. Verify webhook signatures server-side using the registered listener ID, match resource.supplementary_data.related_ids.order_id to the saved order and process fulfillment idempotently. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release goods or services once. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and suggest retrying or another method. For missed or delayed webhooks, GET /v2/checkout/orders/{order_id} only as a fallback within rate limits. An order-level COMPLETED status is insufficient. Before reporting success or fulfilling through this fallback, verify that every purchase unit has captures and every capture is COMPLETED. Missing country_code produces HTTP 400. An unenrolled seller, missing processing_instruction or payment denial by PayU or the bank produces HTTP 422.

## Positions 67–69

[Evidence and questions](queries/q67-69/a47cff7b5104/input.json) · [Reviewer answers](queries/q67-69/a47cff7b5104/answer.json)

### 67. PayPal developer portal · Accept Pix International payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pix-international.md) · [December evidence](../../../../raw/paypal-new/pix-international-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 44, 45, 46, 48, 54, 56, 58, 60

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Pix International payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pix-international]] → https://developer.paypal.com/pix-international. The December 26, 2026 overview covers Pix International ecommerce bank transfers, eligibility, capabilities, payment lifecycle and the choice between Orders v2 API and JavaScript SDK integration.

**PASS**  Which buyer and seller locations, currency and refund conditions does the pix-international overview specify, and what integration or eligibility limits apply?

Buyers must be in Brazil. Eligible sellers are in the 33 countries listed on line 26, comprising EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Presentment and processing use BRL, with USD settlement at T+2. Refunds and vaulting are unsupported. Disputes are supported. Pix International is a buyer-authorized push payment using redirect authentication and CAPTURE intent. Sellers cannot pull funds. Required buyer information includes country code, email, full name, tax ID and tax ID type. Orders v2 creates orders server-side and redirects buyers through the returned payer-action link. The JavaScript SDK checks eligibility, renders the button and starts payment. PayPal captures automatically after approval. Fulfill only upon PAYMENT.CAPTURE.COMPLETED. The buyer's return does not establish payment success.

### 68. PayPal developer portal · Integrate Pix International using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pix-international-js-sdk.md) · [December evidence](../../../../raw/paypal-new/pix-international/js-sdk-2026-12-26.md) · Lines 15, 19, 23, 24, 26, 35, 42, 49, 51, 54, 55, 58, 68, 69, 70, 87, 111, 115, 119, 127, 128, 141, 145, 170, 174, 200, 208, 212, 213, 214, 215, 216, 222, 225, 226

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Pix International using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pix-international-js-sdk]] → https://developer.paypal.com/pix-international/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time Pix International payments, including eligibility checks, hosted name collection, button rendering, popup approval and server-side Orders v2 creation.

**PASS**  For pix-international, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Pix International enablement approval, onboard sellers before accepting payments and configure the business account to accept and convert payments. Progressive onboarding is unsupported. Initialize SDK v6 with a browser-safe client ID and pix-international-payments. Check seller, buyer country and BRL currency eligibility through findEligibleMethods and isEligible("pix_international") before rendering. Remove sandbox-only testBuyerCountry and use live credentials in production. The hosted field collects only the full name. Collect email, tax ID and tax ID type separately and send them to the server despite their omission from the createOrder sample. Validate the field and invoke start() directly from the button click with popup presentation and the order promise. Set processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal captures automatically after buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill only on PAYMENT.CAPTURE.COMPLETED because the buyer may close checkout before the callback runs. CHECKOUT.ORDER.APPROVED alone is insufficient. Declines do not establish success. CHECKOUT.PAYMENT-APPROVAL.REVERSED means capture was not completed in time and PayPal cancels the order and refunds the buyer. This automatic reversal does not establish merchant refund support.

### 69. PayPal developer portal · Integrate Pix International using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-pix-international-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/pix-international/orders-v2-api-2026-12-26.md) · Lines 11, 15, 19, 20, 21, 22, 23, 24, 26, 30, 34, 39, 44, 45, 50, 73, 111, 112, 113, 114, 115, 116, 120, 122, 126, 130, 131, 132, 162, 165, 170, 174, 180, 181, 182, 183, 184

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Pix International using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-pix-international-orders-v2-api]] → https://developer.paypal.com/pix-international/orders-v2-api. The December 26, 2026 guide covers custom checkout using Orders v2 for server-side order creation, buyer redirection, automatic capture and asynchronous payment confirmation. PayPal-rendered buttons belong to the separate JavaScript SDK guide.

**PASS**  For pix-international, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Pre-onboard sellers for Pix International. Progressive onboarding is unsupported. Buyers must be in Brazil and presentment and processing must use BRL. Subscribe to capture completion and decline webhooks. Send an authenticated POST /v2/checkout/orders with CAPTURE intent, ORDER_COMPLETE_ON_PAYMENT_APPROVAL, a BRL purchase amount and payment_source.pix_international containing country_code BR, email, name.full_name, tax_info.tax_id and tax_info.tax_id_type. experience_context is optional. A successful 200 OK response with PAYER_ACTION_REQUIRED means approval remains outstanding. Save the order ID and redirect using the returned payer-action URL without constructing it yourself. Pix International captures automatically upon buyer approval. Do not call capture separately. Approval can occur after checkout closes. Match resource.supplementary_data.related_ids.order_id to the saved ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. Never fulfill while PAYER_ACTION_REQUIRED. For PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, notify the buyer and offer another method. Inspect most_recent_errors for order declines. For late or missing webhooks, GET /v2/checkout/orders/{id} provides a fallback status check, with COMPLETED indicating success. Keep webhooks primary and observe polling rate limits. Missing country code produces a 400 error. Missing processing_instruction or incomplete seller onboarding produces a 422 error.

## Positions 70–72

[Evidence and questions](queries/q70-72/04efe5e2fa0c/input.json) · [Reviewer answers](queries/q70-72/04efe5e2fa0c/answer.json)

### 70. PayPal developer portal · Accept Scalapay payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-scalapay.md) · [December evidence](../../../../raw/paypal-new/scalapay-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 38, 41, 42, 43, 45, 51, 53, 55, 57

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Scalapay payments and what is its scope?

The December 26, 2026 route https://developer.paypal.com/scalapay is the Accept Scalapay payments overview. [[paypal-apm]] → [[source-paypal-portal-scalapay]]. It covers ecommerce buy now, pay later eligibility, capabilities, payment lifecycle and the choice between Orders v2 API and JavaScript SDK integrations. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the scalapay overview specify, and what integration or eligibility limits apply?

Eligible buyers are in Austria, Belgium, Finland, France, Germany, Italy, the Netherlands, Portugal and Spain. The 30 seller countries listed on line 26 comprise EU members except Croatia, plus Liechtenstein, Norway, the United Kingdom and the United States. Presentment, processing and settlement are EUR only, with T+3 settlement. Full, partial and multiple refunds are supported within 90 days of capture for Pay in 3 and 120 days for Pay in 4. Buyers pay the first of three or four equal monthly installments at purchase, and Scalapay charges the remaining installments on their due dates. This is a buyer-authorized push payment with CAPTURE intent. Merchants cannot pull funds or vault Scalapay. Buyer country code, email, full name, phone country code and phone number are required. Orders v2 supports server-created orders and redirects. The SDK checks eligibility and renders the button. The overview attributes automatic capture to PayPal and requires PAYMENT.CAPTURE.COMPLETED before fulfillment. Buyer return alone is insufficient.

### 71. PayPal developer portal · Integrate Scalapay using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-scalapay-js-sdk.md) · [December evidence](../../../../raw/paypal-new/scalapay/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 23, 24, 25, 26, 34, 41, 48, 50, 53, 54, 57, 67, 68, 69, 70, 86, 110, 114, 118, 140, 144, 153, 155, 156, 169, 173, 199, 207, 211, 212, 213, 214, 215, 221, 224, 225

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Scalapay using the JavaScript SDK and what is its scope?

The December 26, 2026 route https://developer.paypal.com/scalapay/js-sdk is Integrate Scalapay using the JavaScript SDK. [[paypal-apm]] → [[source-paypal-portal-scalapay-js-sdk]]. It documents JavaScript SDK v6 one-time popup payments, eligibility checks, hosted name collection, button rendering and server-side Orders v2 creation. Custom checkout has a separate Orders v2 guide.

**PASS**  For scalapay, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Scalapay approval, onboard sellers before accepting payments and configure the business account to accept and convert payments. Progressive onboarding is unsupported. Load the v6 core SDK with a browser-safe client ID and the scalapay-payments component. Check seller, buyer country and currency eligibility before rendering. FR and EUR are sandbox examples. Remove testBuyerCountry and use live credentials in production. Create a one-time payment session, collect email and phone details separately from the hosted full-name field, validate the field and start the popup directly from the button click handler. The server creates the order with ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal completes and captures automatically upon buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill only after PAYMENT.CAPTURE.COMPLETED because the buyer can close checkout before onApprove runs. CHECKOUT.ORDER.APPROVED alone confirms approval. Order or capture decline does not authorize fulfillment. If capture times out, CHECKOUT.PAYMENT-APPROVAL.REVERSED means PayPal cancels the order and refunds the buyer.

### 72. PayPal developer portal · Integrate Scalapay using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-scalapay-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/scalapay/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 19, 20, 21, 22, 23, 25, 29, 33, 38, 40, 41, 43, 44, 49, 54, 72, 99, 110, 111, 112, 113, 114, 115, 119, 121, 125, 129, 130, 131, 161, 164, 169, 173, 179, 180, 181, 182, 183

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Scalapay using the Orders v2 API and what is its scope?

The December 26, 2026 route https://developer.paypal.com/scalapay/orders-v2-api is Integrate Scalapay using the Orders v2 API. [[paypal-apm]] → [[source-paypal-portal-scalapay-orders-v2-api]]. It covers custom checkout with server-side order creation, buyer redirection, automatic capture and asynchronous payment confirmation. PayPal-rendered buttons belong to the separate JavaScript SDK guide.

**PASS**  For scalapay, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Pre-onboard sellers for Scalapay. Progressive onboarding is unsupported. Present and process in EUR for buyers in Austria, Belgium, Finland, France, Germany, Italy, the Netherlands, Portugal or Spain. Obtain an access token and subscribe to capture webhooks. Send an authenticated POST to /v2/checkout/orders with a request ID, EUR purchase amount, intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL and payment_source.scalapay. Required buyer fields are the two-character country code, email, full name, phone calling code without + and digits-only national number. experience_context is optional. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is still outstanding. Save the order ID and redirect using the returned payer-action URL. Never construct it yourself. The buyer authenticates and approves through Scalapay. This guide explicitly attributes automatic capture on approval to Scalapay, whereas the overview attributes it to PayPal. Make no separate capture call. Approval may occur after checkout closes. Match resource.supplementary_data.related_ids.order_id to the saved ID. Confirm payment to the buyer and release goods or services after PAYMENT.CAPTURE.COMPLETED. Buyer return and PAYER_ACTION_REQUIRED are insufficient. For PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, inform the buyer and offer another method. Inspect most_recent_errors for order declines. For missing or late webhooks, GET /v2/checkout/orders/{id} and check for COMPLETED while respecting polling limits. Webhooks remain the primary signal.

The Orders v2 guide names Scalapay as the capture actor on line 22, while the overview names PayPal. The installed source explicitly preserves this discrepancy. Both guides establish automatic capture and webhook-based fulfillment.

## Positions 73–75

[Evidence and questions](queries/q73-75/be145d9cb1f6/input.json) · [Reviewer answers](queries/q73-75/be145d9cb1f6/answer.json)

### 73. PayPal developer portal · Accept Skrill payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-skrill.md) · [December evidence](../../../../raw/paypal-new/skrill-2026-12-26.md) · Lines 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 42, 43, 44, 46, 52, 54, 56, 58

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Skrill payments and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-skrill]] → https://developer.paypal.com/skrill. The December 26, 2026 overview covers Skrill ecommerce wallet eligibility, capabilities, payment lifecycle and the choice between Orders v2 API and JavaScript SDK integration. It specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the skrill overview specify, and what integration or eligibility limits apply?

Buyers are worldwide. Sellers are limited to the 33 countries listed on line 26, comprising EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Presentment, processing and settlement support EUR, GBP and USD, with T+3 settlement. Full, partial and multiple refunds are supported within 180 days. Skrill is a redirect-based push payment requiring the buyer's country code, full name and authorization for each payment. Sellers cannot pull funds or vault the wallet. The payment intent is CAPTURE. With Orders v2, the seller's server creates the order and redirects the buyer through payer-action. PayPal captures automatically after approval. Fulfill only upon PAYMENT.CAPTURE.COMPLETED, since the buyer's return does not confirm payment. The SDK option checks eligibility, renders the button and starts payment.

### 74. PayPal developer portal · Integrate Skrill using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-skrill-js-sdk.md) · [December evidence](../../../../raw/paypal-new/skrill/js-sdk-2026-12-26.md) · Lines 14, 18, 22, 23, 24, 25, 26, 34, 41, 48, 53, 57, 67, 68, 69, 70, 86, 110, 111, 116, 138, 142, 167, 171, 197, 205, 209, 210, 211, 212, 213, 219, 222, 223

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Skrill using the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-skrill-js-sdk]] → https://developer.paypal.com/skrill/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6 one-time Skrill payments, including eligibility, hosted name collection, button rendering, popup approval, server-side Orders v2 creation and webhook handling.

**PASS**  For skrill, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Skrill approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept and convert payments and observe the alternative payment methods agreement. Load v6 core, initialize with a browser-safe client ID and the skrill-payments component, then check findEligibleMethods with the order currency and isEligible("skrill") before rendering. Eligibility depends on seller onboarding, buyer country and currency. Use a live client ID and remove testBuyerCountry in production. Create a one-time session, validate the hosted full-name field and start the popup directly from the button click handler. The server creates the Orders v2 order with ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal completes and captures automatically following buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED confirms approval alone, and the buyer may close checkout before the callback runs. Order or capture declines do not authorize fulfillment. CHECKOUT.PAYMENT-APPROVAL.REVERSED signals that capture did not occur in time and PayPal cancels the order and refunds the buyer. The guide specifies no numeric capture deadline.

### 75. PayPal developer portal · Integrate Skrill using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-skrill-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/skrill/orders-v2-api-2026-12-26.md) · Lines 10, 14, 18, 19, 20, 21, 22, 24, 28, 32, 37, 39, 40, 42, 43, 44, 47, 66, 99, 100, 101, 105, 107, 111, 115, 116, 117, 147, 150, 155, 159, 165, 166, 167, 168, 169

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Skrill using the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-skrill-orders-v2-api]] → https://developer.paypal.com/skrill/orders-v2-api. The December 26, 2026 guide covers custom checkout using Orders v2 for server-side Skrill order creation, redirected buyer approval, automatic capture, asynchronous payment confirmation and fulfillment.

**PASS**  For skrill, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers for Skrill before accepting payments. Progressive onboarding is unsupported. Obtain an access token, use EUR, GBP or USD for presentment and processing, and subscribe to capture webhooks. The server sends POST /v2/checkout/orders with bearer authorization, a PayPal-Request-Id in the sample, purchase-unit amount and currency, intent CAPTURE and processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL. Supply payment_source.skrill.country_code as the buyer's two-character ISO 3166-1 code and payment_source.skrill.name.full_name as the account holder's full name. experience_context is optional. A successful 200 OK with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect to the returned payer-action URL without constructing it yourself. The buyer authenticates with Skrill and can approve after closing checkout. This guide attributes automatic capture upon approval to Skrill and prohibits a separate capture call. Match resource.supplementary_data.related_ids.order_id to the saved order ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, notify the buyer and offer another payment method. Inspect most_recent_errors for an order decline. If a webhook is late or missing, GET /v2/checkout/orders/{id} and check for COMPLETED while respecting polling rate limits. Never fulfill while PAYER_ACTION_REQUIRED persists. Use the live API host and live credentials for production.

## Positions 76–78

[Evidence and questions](queries/q76-78/fb698ac7eb3f/input.json) · [Reviewer answers](queries/q76-78/fb698ac7eb3f/answer.json)

### 76. PayPal developer portal · Accept Thailand Banks payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-thailand-banks.md) · [December evidence](../../../../raw/paypal-new/thailand-banks-2026-12-26.md) · Lines 11, 15, 17, 21, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 48, 49, 50, 54, 55, 56, 58, 64, 66, 68, 70

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Thailand Banks payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-thailand-banks]] → https://developer.paypal.com/thailand-banks. The December 26, 2026 overview covers Thailand Banks ecommerce bank redirects, eligibility, payment capabilities, lifecycle and the choice between Orders v2 API and JavaScript SDK checkout.

**PASS**  Which buyer and seller locations, currency and refund conditions does the thailand-banks overview specify, and what integration or eligibility limits apply?

Buyers must be in Thailand (`TH`). The 33 eligible seller countries are the EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. The definitive list is on line 28. Presentment, processing and settlement use `THB`, with T+3 settlement. Refunds are unsupported and dispute support is unconfirmed. Contact the account manager about disputes. Each push payment requires a new `CAPTURE` order, the buyer's country code and full name, and individual bank approval. Sellers cannot pull funds. Vaulting, saved payment methods and one-click checkout are unavailable. Orders v2 supports server-created orders and bank redirects. The JavaScript SDK checks eligibility and renders checkout. PayPal captures automatically on approval. Fulfill only after the authoritative `PAYMENT.CAPTURE.COMPLETED` webhook confirms capture, even if the buyer never returns.

### 77. PayPal developer portal · Integrate Thailand Banks using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-thailand-banks-js-sdk.md) · [December evidence](../../../../raw/paypal-new/thailand-banks/js-sdk-2026-12-26.md) · Lines 7, 11, 14, 18, 22, 23, 25, 30, 34, 41, 49, 51, 54, 55, 58, 68, 69, 70, 71, 87, 111, 112, 117, 139, 143, 152, 154, 168, 172, 198, 206, 210, 211, 212, 213, 214, 220, 223, 224

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Thailand Banks using the JavaScript SDK and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-thailand-banks-js-sdk]] → https://developer.paypal.com/thailand-banks/js-sdk. The December 26, 2026 guide covers JavaScript SDK v6-rendered Thailand Banks one-time THB checkout, with server-side Orders v2 creation, popup approval and webhook-based fulfillment.

**PASS**  For thailand-banks, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Thailand Banks approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept payments and convert them to its default currency. Load SDK v6 core with `thailand-banks-payments`, check THB eligibility using `findEligibleMethods` and `isEligible("thailand_banks")` before rendering, and require an eligible seller and buyer country. Sandbox `testBuyerCountry` is `TH` and must be removed when switching to the live SDK and client ID. Create a one-time payment session, validate the hosted full-name field and start the popup directly from the button click handler. The server creates the order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal captures automatically upon buyer approval. In `onApprove`, read the order using `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS`. Fulfill idempotently on server-verified `PAYMENT.CAPTURE.COMPLETED` and ignore events that fail verification. Buyer approval, `CHECKOUT.ORDER.APPROVED` or the browser callback alone cannot establish fulfillment readiness. The buyer may close checkout before the callback runs. Capture or order declines indicate failure. If an approved order is not captured in time, `CHECKOUT.PAYMENT-APPROVAL.REVERSED` signals that PayPal cancels the order and refunds the buyer.

### 78. PayPal developer portal · Integrate Thailand Banks using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-thailand-banks-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/thailand-banks/orders-v2-api-2026-12-26.md) · Lines 11, 15, 19, 20, 21, 22, 23, 25, 29, 33, 38, 40, 41, 43, 44, 49, 55, 56, 58, 67, 89, 100, 101, 102, 106, 108, 112, 114, 118, 119, 120, 152, 157, 162, 166, 172, 173, 174, 175, 176

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Thailand Banks using the Orders v2 API and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-thailand-banks-orders-v2-api]] → https://developer.paypal.com/thailand-banks/orders-v2-api. The December 26, 2026 Orders v2 API guide covers merchant-built checkout, server-side Thailand Banks order creation, buyer redirection, automatic capture and asynchronous payment confirmation.

**PASS**  For thailand-banks, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers before accepting payments. Progressive onboarding is unsupported. Buyers must be in Thailand and presentment and processing must use `THB`. Subscribe to webhooks. Send an authenticated `POST /v2/checkout/orders` with a `PayPal-Request-Id`, the THB purchase amount, `intent=CAPTURE`, `processing_instruction=ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.thailand_banks` containing `country_code=TH` and `name.full_name`. `experience_context` is optional. A successful `200 OK` with `PAYER_ACTION_REQUIRED` means approval is outstanding. Save the order ID and redirect using the returned `payer-action` URL without constructing it yourself. PayPal captures automatically when the buyer approves. Never call capture separately. Approval may occur after checkout closes. Verify webhook signatures server-side, discard failed verification and match capture events using `resource.supplementary_data.related_ids.order_id` or order declines using `resource.id`. Fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`, notify the buyer and release the goods or service. For `PAYMENT.CAPTURE.DECLINED` or `CHECKOUT.ORDER.DECLINED`, inform the buyer and offer another payment method. While payer action remains outstanding, wait without fulfilling. For missing or delayed webhooks, use `GET /v2/checkout/orders/{id}` within rate limits. Order-level `COMPLETED` can also represent a decline. Fulfill from this fallback only when `purchase_units[0].payments.captures[0].status` is `COMPLETED` for the expected amount.

## Positions 79–81

[Evidence and questions](queries/q79-81/38df34c7e776/input.json) · [Reviewer answers](queries/q79-81/38df34c7e776/answer.json)

### 79. PayPal developer portal · Verkkopankki

[Source](../../../../wiki/sources/paypal/source-paypal-portal-verkkopankki.md) · [December evidence](../../../../raw/paypal-new/verkkopankki-2026-12-26.md) · Lines 12, 16, 18, 22, 26, 27, 28, 29, 30, 31, 32, 33, 35, 39, 47, 48, 49, 50, 58, 59, 60, 64, 65, 69, 73, 74

**PASS**  Which December 26, 2026 PayPal portal route covers Verkkopankki and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-verkkopankki]] → https://developer.paypal.com/verkkopankki. The December 26, 2026 overview covers Finnish online bank transfers, eligibility, participant responsibilities, the redirect and capture lifecycle, refunds, and the separate Orders v2 API and JavaScript SDK integration options.

**PASS**  Which buyer and seller locations, currency and refund conditions does the verkkopankki overview specify, and what integration or eligibility limits apply?

Payers must be in Finland (FI). Sellers must be in one of the 33 countries listed at line 39, comprising EU countries except Croatia, plus Australia, Canada, Liechtenstein, Mexico, Norway, the United Kingdom and the United States. Ecommerce payments require EUR, CAPTURE intent and a redirect flow. Settlement is T+3. Vaulting, saved payment methods and one-click checkout are unavailable. Verkkopankki authenticates the payer and records approval. PayPal automatically captures on approval without a separate authorization step, even if checkout has closed. The seller fulfills only after PAYMENT.CAPTURE.COMPLETED. A return redirect is only a hint, and PAYMENT.CAPTURE.DECLINED indicates failure. PayPal processes full, partial and multiple refunds within 14 days of capture through the capture's refund link.

### 80. PayPal developer portal · Integrate Verkkopankki using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-verkkopankki-js-sdk.md) · [December evidence](../../../../raw/paypal-new/verkkopankki/js-sdk-2026-12-26.md) · Lines 15, 19, 21, 25, 26, 27, 28, 29, 30, 31, 39, 46, 54, 56, 58, 59, 61, 73, 90, 114, 115, 120, 127, 128, 129, 142, 146, 155, 157, 158, 159, 171, 175, 190, 191, 192, 197, 216, 220, 222, 226, 227, 228, 229, 235, 237

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Verkkopankki using the JavaScript SDK and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-verkkopankki-js-sdk]] → https://developer.paypal.com/verkkopankki/js-sdk. The December 26, 2026 JavaScript SDK v6 guide covers one-time Verkkopankki checkout with PayPal-hosted payment fields and a button, server-side Orders v2 creation and webhook confirmation.

**PASS**  For verkkopankki, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Onboard sellers before accepting payments. Progressive onboarding is unsupported. Require Finnish payers and EUR, configure server endpoints for order creation and retrieval, and subscribe to webhooks. Load /web-sdk/v6/core with verkkopankki-payments, check seller and payer eligibility before rendering, and use testBuyerCountry FI only in sandbox. Create a one-time payment session, mount the hosted full-name field, and collect email separately for the server's order request even though the browser sample omits it. Validate the field and start the popup directly from the button click with the createOrder promise. Set processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL so PayPal captures automatically. In onApprove, retrieve the order rather than capturing again, which returns 422 ORDER_COMPLETION_IN_PROGRESS. Show success only when at least one purchase unit exists, every unit has captures and every capture is COMPLETED. Otherwise show pending and await the webhook. Approval can occur after checkout closes. Verify webhook signatures server-side using the registered listener ID and fulfill idempotently only on PAYMENT.CAPTURE.COMPLETED. CHECKOUT.ORDER.APPROVED alone is insufficient. A declined capture requires withholding fulfillment and offering retry or another method. An approval reversal means PayPal missed the capture window, canceled and refunded the order, and the payer should be notified.

### 81. PayPal developer portal · Integrate Verkkopankki using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-verkkopankki-orders-api.md) · [December evidence](../../../../raw/paypal-new/verkkopankki/orders-api-2026-12-26.md) · Lines 11, 15, 17, 21, 22, 23, 24, 25, 26, 27, 31, 35, 40, 42, 43, 45, 46, 71, 73, 79, 80, 81, 85, 115, 117, 121, 123, 127, 128, 160, 163, 168, 172, 178, 179, 180, 181

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Verkkopankki using the Orders v2 API and what is its scope?

[[paypal-index]] and [[paypal-apm]] → [[source-paypal-portal-verkkopankki-orders-api]] → https://developer.paypal.com/verkkopankki/orders-api. The December 26, 2026 Orders v2 API guide covers merchant-controlled server-side checkout, order creation, payer redirection, automatic capture and asynchronous webhook confirmation.

**PASS**  For verkkopankki, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers before accepting payments, including partner-managed sellers. Progressive onboarding is unsupported. Obtain sandbox credentials and an access token, configure a webhook listener, and collect the Finnish payer's full name and email. POST /v2/checkout/orders with bearer authentication and a unique PayPal-Request-Id per order for duplicate prevention. Set intent to CAPTURE and processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. Supply payment_source.verkkopankki with required country_code FI, email and account-holder name, plus the EUR amount in purchase_units. The documented 200 OK response with PAYER_ACTION_REQUIRED means approval is outstanding. Save the order ID and redirect using the returned payer-action URL. PayPal captures automatically when the payer approves, potentially after checkout closes. The browser return does not confirm payment. Verify webhook signatures server-side with the registered listener ID and match resource.supplementary_data.related_ids.order_id to the saved order ID. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the payer and release goods or services exactly once. On PAYMENT.CAPTURE.DECLINED, withhold fulfillment and offer retry or another method. If a webhook is missed or delayed, GET /v2/checkout/orders/{id} can check for COMPLETED order status, with rate-limited polling only as a fallback. The guide directs fulfillment after the completed-capture webhook. Missing country_code produces 400. An unonboarded seller, bank denial or missing processing_instruction produces 422.

## Positions 82–84

[Evidence and questions](queries/q82-84/5b63a075b84d/input.json) · [Reviewer answers](queries/q82-84/5b63a075b84d/answer.json)

### 82. PayPal developer portal · Accept Wero payments

[Source](../../../../wiki/sources/paypal/source-paypal-portal-wero.md) · [December evidence](../../../../raw/paypal-new/wero-2026-12-26.md) · Lines 1, 2, 11, 15, 17, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 39, 42, 43, 44, 46, 52, 54, 56, 58

**PASS**  Which December 26, 2026 PayPal portal route covers Accept Wero payments and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/wero, reached through [[paypal-index]] or [[paypal-apm]] → [[source-paypal-portal-wero]]. Accept Wero payments is the overview of Wero's bank-funded push wallet, eligibility, capabilities, payment lifecycle and integration choices between Orders v2 and the JavaScript SDK. The overview specifies no SDK version.

**PASS**  Which buyer and seller locations, currency and refund conditions does the wero overview specify, and what integration or eligibility limits apply?

Eligible buyers are in Belgium, France, Germany, Luxembourg and the Netherlands. Sellers must be in the European Union and the market segment is ecommerce. Presentment, processing and settlement use EUR only. Full, partial and multiple refunds are supported within 12 months. The overview lists T+3 settlement but also describes near-real-time settlement without reconciling those statements. Wero requires redirect authentication, CAPTURE intent, buyer country code and full name. Buyers authorize each payment in Wero. Merchants cannot pull funds or vault the wallet. With Orders v2, the merchant server creates the order and redirects the buyer through payer-action. PayPal captures automatically after approval. Fulfill only after PAYMENT.CAPTURE.COMPLETED, since the buyer's return does not establish success. The SDK option checks eligibility, renders the button and starts payment.

### 83. PayPal developer portal · Integrate Wero using the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-wero-js-sdk.md) · [December evidence](../../../../raw/paypal-new/wero/js-sdk-2026-12-26.md) · Lines 1, 2, 7, 11, 14, 18, 22, 23, 24, 25, 26, 34, 41, 46, 48, 50, 53, 54, 57, 67, 68, 69, 74, 86, 92, 110, 111, 116, 138, 142, 151, 153, 154, 155, 167, 171, 197, 205, 209, 210, 211, 212, 213, 219, 221, 222, 223, 228

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Wero using the JavaScript SDK and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/wero/js-sdk, reached through [[paypal-index]] or [[paypal-apm]] → [[source-paypal-portal-wero-js-sdk]]. Integrate Wero using the JavaScript SDK covers one-time checkout with JavaScript SDK v6, hosted buyer-name collection, eligibility checks, popup approval and server-side Orders v2 order creation.

**PASS**  For wero, which JavaScript SDK version or setup is documented, who handles capture, and what confirms that an order can be fulfilled?

Request Wero approval through the applicable sandbox and live business signup flows and onboard sellers before accepting payments. Progressive onboarding is unsupported. Configure the business account to accept payments and convert them to its default currency. Adding funding sources entails agreement to PayPal's alternative payment methods agreement. Load the v6 core SDK and initialize it with a browser-safe client ID and the wero-payments component. Check EUR eligibility with findEligibleMethods and isEligible("wero") before rendering the hosted full-name field and button. Seller onboarding, buyer country and currency determine eligibility. Use testBuyerCountry only in sandbox and switch to a live client ID for production. Create a one-time Wero session, validate the name and call start() directly from the click handler with popup presentation and the createOrder() promise. The server sets processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL. PayPal completes and captures automatically after buyer approval. In onApprove, read the order using data.orderId. Manual capture returns 422 ORDER_COMPLETION_IN_PROGRESS. Fulfill on PAYMENT.CAPTURE.COMPLETED. Buyer approval or CHECKOUT.ORDER.APPROVED alone is insufficient, and the buyer may close checkout before the callback runs. A capture decline means failure. If approval is reversed because capture did not occur in time, PayPal cancels the order and refunds the buyer.

### 84. PayPal developer portal · Integrate Wero using the Orders v2 API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-wero-orders-v2-api.md) · [December evidence](../../../../raw/paypal-new/wero/orders-v2-api-2026-12-26.md) · Lines 1, 2, 10, 14, 18, 19, 20, 21, 22, 23, 25, 29, 33, 38, 40, 43, 44, 49, 54, 56, 58, 67, 89, 100, 101, 102, 106, 108, 112, 116, 117, 118, 148, 151, 156, 160, 166, 167, 168, 169, 170

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Wero using the Orders v2 API and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/wero/orders-v2-api, reached through [[paypal-index]] or [[paypal-apm]] → [[source-paypal-portal-wero-orders-v2-api]]. Integrate Wero using the Orders v2 API covers custom checkout with server-side order creation, buyer redirection to Wero, automatic capture and asynchronous payment confirmation. The PayPal-rendered button belongs to the separate JavaScript SDK guide.

**PASS**  For wero, how does the server request an order and handle approval, capture and fulfillment, including any asynchronous outcome?

Onboard sellers for Wero before accepting payments. Progressive onboarding is unsupported. Presentment and processing require EUR, and buyers must be located in Belgium, France, Germany, Luxembourg or the Netherlands. Subscribe to capture completion and decline webhooks. The server sends an authenticated POST to /v2/checkout/orders with intent CAPTURE, processing_instruction ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the EUR purchase amount and payment_source.wero containing the buyer's two-character ISO country_code and the account holder's name.full_name. experience_context is optional. Use the sandbox API and access token for testing, then the live API host and live credentials for production. A successful creation returns 200 OK with PAYER_ACTION_REQUIRED. Save the order ID and redirect using the returned payer-action URL without constructing it yourself. The buyer authenticates and approves in Wero, which captures automatically on approval. Never call capture separately. Approval can occur after checkout closes. Match webhook resource.supplementary_data.related_ids.order_id to the saved order ID. Wait without fulfilling while PAYER_ACTION_REQUIRED. On PAYMENT.CAPTURE.COMPLETED, confirm payment to the buyer and release the goods or service. On PAYMENT.CAPTURE.DECLINED or CHECKOUT.ORDER.DECLINED, notify the buyer and offer another payment method. Inspect most_recent_errors for an order decline. If a webhook is late or missing, check GET /v2/checkout/orders/{id} within API rate limits. COMPLETED indicates payment success, with webhooks remaining the primary signal.

# S33 Stripe source worker and reviewer notes

Read the exact trusted order, fresh pinned primary through EOF, and the accepted triage receipt. Preserve existing source identity, metadata and unrelated content. Use the assigned date and exact dated section title. Keep the new raw first in frontmatter, followed by the existing entries in their original order. Add its exact qualified locator under Raw Sources. Update IDs start with the assigned job ID and a hyphen. Proof keys are job_id, attempt, raw_sha256 and read_ranges. All evidence is retained documentation.

## Fixed samples

- Connect sandbox testing covers OAuth test allowances, account verification fixtures and optional capability enforcement, regional payout tables, US test bank ownership, top-up outcomes and fictitious Singapore profiles. Keep individual versus business address effects, test versus live conditions, and bank versus debit card results distinct. The tested guide supplies overall Connect behaviors and links to the separate dedicated verification guide. Do not republish credential-looking example IDs or repeat the country-by-country fixture tables.
- Connect upcoming requirements captures v1 programs. Preserve dated Europe, Netherlands, Brazil, Singapore, recipient address and US scopes. Distinguish program phase, requirements hashes, evidence alternatives, address validation, liveness, representatives and role-based ownership or directorship. The Brazil table and test fixture disagree for the inactive-ID example. The table lists verification_failed_id_number_inactive while the CPF testing example uses verification_document_id_number_mismatch. The suspended CPF table marks failure, while nearby prose describes a suspended-status grace period. Attribute both where present. Singapore keeps the registered address document alternative and its additional_verification purpose separate from the constitution upload with account_requirement. The private-company owner threshold is 25% or more. The US section's US-resident owner volume threshold and the USD 600 or 30-day TIN verification treatment are independent conditions within that dated guidance.
- The Customer Portal overview adds scoped five-minute unused and one-hour active session windows, platform-owned Connect configuration, feature limitations, payment method conditions and trial update behavior. Cross-link the Session lifecycle and event and Session visibility and branding sections. Keep test/referenced endpoint behavior and the guide's product limits separate. Payment method coverage is a dated snapshot.

## Platform variants

- Keep the May full Embedded Components guide, the November selector, and each fully captured November platform guide separate by date and platform. Preserve each variant's location wording, Link scopes, prerequisites, callback contracts and platform-specific signatures. A browser checkout success message does not establish on-chain delivery, which the Web example tracks separately through fulfillment webhooks. Keep mobile test hardware notes appearing on the Web page attributed as such. Android's opening US except New York language and its EU scenario details are both present. Keep geography and account availability qualified. EU KYC captures describe the platform-specific customer verification and separately documented wallet ownership flow. Where funding or runtime conditions conflict, retain the exact captured distinctions.

## Data and Analytics

- The Connect merchants SQL uses connect_controller_fees_payer and connect_controller_dashboard_type while the table names responsibilities_fee_collector and dashboard. The example labels NOT_STARTED but the filter excludes null started_onboarding_at. Preserve this as a documentation and example mismatch. Keep merchant scope and authorization distinct from account enumeration via REST.
- In Sigma Billing, cross-link the discrete official REST Meter Event Summary Query window in source-stripe-api-billing-meter-event-summary-list. Attribute SQL joins, test-mode behavior, and date-filter examples to the appropriate analytics surface and exact capture.
- The Data API overview names v2.data.query_run.* and v2.data.report_run.*. The existing April preview Query Runs source has v2.data.reporting.query_run.*. Preserve dated namespaces without inferring a rename. The November overview discusses a running result at create, while its separate Reports v2 guide documents same-ID reuse that may already be succeeded.
- Keep Analytics API metrics separate from Billing Dashboard metrics and Meter Usage Analytics. Cross-link but distinguish the hosted PostgreSQL delivery path from GitHub Sync Engine.
- Connect analytical Payments is a distinct SQL table. Its payment-method sample COUNT(*) counts charge-currency rows, and its settlement and margin aggregates omit currency normalization. Current-platform monthly joins use connected account, month and currency instead of platform_merchant_id. Keep Dashboard margins and account-scoped reporting out of inferences about this table's scope.
- Reports v2 documents a preview API. Keep representative template default_sql, exact run SQL when accessible, signed file link lifetime, and result retention independent. Same-ID cache hits may already be succeeded, with separate eligibility and absence of a new creation event. Preserve report account context and distinct live, sandbox and global throttle scopes.
- Add Customer Portal deep links under a distinct dated section. Keep the earlier Dahlia customer_update record and the latest guide's selectable flows and completion modes attributed to their own evidence.
- The Embedded Components overview states US and EU excluding New York and EU-only AmEx, while the same-date Web full guide opens with US excluding New York and still describes EU-specific conditions. Attributing both scopes is necessary. Its high-level backend confirmation narrative does not substitute for Web's explicit performCheckout callback contract.
- Add the v1 service agreement updates as a dated level-four peer to the existing November 2026 Connect v1 service agreement types within Create and collect requirements. Preserve the before-acceptance Accounts Update scope and post-acceptance account replacement distinct from v2 configuration.
- The service agreement updates capture supports new acceptance after ownership transfer or verified TIN updates, with date/IP and separate disclosures. The sibling source about agreement types supplies the independently scoped immutability and replacement after acceptance.
- The Dashboard Customer Portal configuration guide can link the API configurations-create section October 2024 Acacia scheduled Portal downgrades and the Sessions Create section Session visibility and branding. Preserve the UI, API field and version scopes for each. For Dashboard search, distinguish the Dashboard UI from the separate REST Search pagination and query contract.
- The Customer Portal self-pause guide belongs in the existing True Pause source beside the older captured history, with a dated qualification clarifying the November self-pause guide is now reviewed. Preserve the old May display-only behavior and source date. Its event table describes active while its eligibility includes past_due and its before-pause text describes retention of current status. Preserve those separate statements. Propose a durable update to replace the existing Customer portal paragraph under Pause API in the pause concept, retaining the May history and pointing to the now reviewed dated source section. Quote the exact evidence and keep the update scoped to the stale sentence.
- Use update ID customer-management-pause-subscriptions-portal-coverage for the approved replacement suggestion. Its anchor is ## Pause API and proposed Markdown should be a complete Customer portal paragraph. Identify the old paragraph in the reviewer reason so promotion can replace precisely rather than duplicate it.
- Place the state tax filing addition under Submit through Tax reporting, retaining the guide's registered-address single-state rule, withholding handling and distinct federal and state outcomes. Keep dated threshold tables in the already linked form-specific sources. Attribute the ambiguous state address-override phrase without inventing a second condition.
- Keep W-8 and W-9 request, submission, accepted, withdrawal and export states distinct. PDF contains full TINs while the CSV control limits output to last four digits or masked values. Exports and request/withdrawal jobs have different expiry and two-hour conditions. Preserve verification and permissions by operation.
- Custom object Records describes an exact exception to generic API v2 idempotency. Record Create rejects idempotency keys in this preview and the generated SDK can retry certain closed-connection errors once despite maxNetworkRetries: 0. It still documents list continuation. Point to the exception from the generic API v2 Idempotent replay heading while preserving its broader scope. In Apps and Workflows, link the independently dated April 2026 preview Workflows API invocation reference.
- The Google Play Store external data connector is distinct from S3 billing usage ingestion. Link related routes while preserving credentials, permissions and imported record categories.
- Scope Custom Objects Search v2 to this preview object family and distinguish its query model from generic Search v1 and from Data API search. Keep app or UI discovery distinct from request behavior.
- The general inbound S3 connector lists TSV and daily default imports, with potentially higher frequency based on template. The meter-specific S3 Billing guide separately documents a five-minute scan. Keep ingestion and outbound Data Pipeline export routes distinct and retain their separate identity, scope and data cadence.
- In the state-filing and 1099 overview additions to the same filing source, preserve the exact pre-generation baseline in both receipts. Give issuer and consolidation a distinct sibling heading within Readiness and overrides, keeping the fee-payer branches, grouped thresholds versus individual forms, source date and withholding and override effects after zeroing. This capture is a Stripe documentation snapshot for those workflows.
- Hosted PostgreSQL troubleshooting can link the separately reviewed setup guide and the GitHub Sync Engine Evidence Boundary under wiki/sources/stripe/github/source-github-sync-engine.md, with scope made explicit.
- Put the tax reporting test summary beside Setup, outreach and filing window. Preserve each test/sandbox limitation and the related Stripe-built e-delivery scope independently.
- The Connect analytical data overview should route to the three exact reviewed dataset guides, while keeping Connect Dashboard margin reports and platform earnings report distinct. Preserve the original tax filing setup target across the tax year and test additions, and the Dashboard W-8/W-9 target across eligibility and connected account submission.
- Place the Stripe-Context section inside Connected-account request context. Preserve the November hierarchy examples and relative-to-key ownership, while keeping the existing Connect Stripe-Account reference and v2 Retrieve scoping guidance intact. The snapshot's supersedes wording supplies neither universal compatibility nor runtime proof.
- The exact base Embedded Components error-handling page is a platform selector. Keep its approved raw pointer distinct from the separately reviewed platform-specific substantive sections.
- The general Connect Testing source receives the separate raw route to its linked testing verification selector. Keep distinct the full Connect testing capture and the onboarding tracking version selector.
- The cloud storage export overview and export customizations are exact separate canonicals. Cross-link the reviewed file organization source for cloud object layout and the export customizations for export controls. The export controls govern pause, schedule and supported Dashboard CSV report delivery.
- Place the Customer Portal cancellation guide near the distinct September Endive FeedbackOption addition in Configurations object. The guide calls the event subscription.updated. Attribute that literal as the guide's wording and do not infer a new event identifier. The dated Retention Rules capture says enabling those rules disables the separate legacy setting and previously configured coupons stop applying.

## Exact direct navigation headings

- data-data-pipeline-real-time-sync-to-postgres-configure uses `## November 2026 configuring hosted PostgreSQL Data Pipeline sync`.
- customer-management-integrate-customer-portal uses `## November 2026 Customer Portal integration`.
- connect-testing uses `## November 2026 Connect sandbox testing`.

## Exact source-section titles

- connect-tax-forms-state-requirements uses November 2026 Connect state tax form filing in wiki/sources/source-stripe-connect-file-tax-forms.md.
- connect-tax-reporting uses November 2026 Connect 1099 issuer and consolidation workflow in wiki/sources/source-stripe-connect-file-tax-forms.md.
- connect-tax-year-changeover uses November 2026 Connect tax year changeover in wiki/sources/source-stripe-connect-get-started-tax-reporting.md.
- connect-test-tax-reporting uses November 2026 Connect tax reporting tests in wiki/sources/source-stripe-connect-get-started-tax-reporting.md.
- connect-testing uses November 2026 Connect sandbox testing in wiki/sources/source-stripe-connect-testing.md.
- connect-top-ups uses November 2026 Connect balance top-ups in wiki/sources/source-stripe-connect-top-ups.md.
- connect-top-ups-with-payment-method uses November 2026 Connect top-ups with bank account PaymentMethods in wiki/sources/source-stripe-connect-top-ups-with-payment-method.md.
- connect-upcoming-requirements-updates uses November 2026 Connect v1 verification requirement programs in wiki/sources/source-stripe-connect-upcoming-requirements-updates.md.
- connect-update-verified-information uses November 2026 Connect verified information updates in wiki/sources/source-stripe-connect-update-verified-information.md.
- connect-updating-service-agreements uses November 2026 connected account service agreement updates in wiki/sources/source-stripe-connect-api-onboarding.md.
- connect-w8-w9-tax-forms uses November 2026 Connect W-8 and W-9 collection eligibility and forms in wiki/sources/source-stripe-connect-enable-w8-w9-tax-forms.md.
- connect-w8-w9-tax-forms-connected-accounts uses November 2026 connected account W-8 and W-9 submission in wiki/sources/source-stripe-connect-enable-w8-w9-tax-forms.md.
- connect-w8-w9-tax-forms-manage uses November 2026 managing Connect W-8 and W-9 requests in wiki/sources/source-stripe-connect-w8-w9-tax-forms-manage.md.
- connect-webhooks uses November 2026 Connect webhooks in wiki/sources/source-stripe-connect-webhooks.md.
- context uses November 2026 Stripe-Context account hierarchy in wiki/sources/source-stripe-api-authentication.md.
- crypto-onramp-embedded-components-error-codes uses November 2026 Embedded Components onramp REST errors in wiki/sources/source-stripe-crypto-onramp-embedded-components-error-codes.md.
- crypto-onramp-embedded-components-error-handling-guide-variant-446e168219 uses November 2026 Android Embedded Components onramp error handling in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc uses November 2026 iOS Embedded Components onramp error handling in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-error-handling-guide-variant-59bf2e349f uses November 2026 React Native Embedded Components onramp error handling in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-error-handling-guide-variant-2e93c5b6c0 uses November 2026 Web Embedded Components onramp error handling in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-integration-guide-variant-446e168219 uses November 2026 Android Embedded Components onramp in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-integration-guide-variant-32408288dc uses November 2026 iOS Embedded Components onramp in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f uses November 2026 React Native Embedded Components onramp in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0 uses November 2026 Web Embedded Components onramp in wiki/sources/source-stripe-crypto-onramp-embedded-components-integration.md.
- crypto-onramp-embedded-components-overview uses November 2026 Embedded Components onramp overview in wiki/sources/source-stripe-crypto-onramp-embedded-components.md.
- crypto-onramp-embedded-components-quickstart uses November 2026 Embedded Components onramp quickstart in wiki/sources/source-stripe-crypto-onramp-embedded-components.md.
- crypto-onramp-embedded-overview uses November 2026 embedded crypto onramp widget overview in wiki/sources/source-stripe-crypto-onramp-embedded-setup.md.
- crypto-onramp-eu-kyc-integration-guide-variant-446e168219 uses November 2026 Android EU onramp KYC and wallet ownership in wiki/sources/source-stripe-crypto-onramp-kyc-integration.md.
- crypto-onramp-eu-kyc-integration-guide-variant-32408288dc uses November 2026 iOS EU onramp KYC and wallet ownership in wiki/sources/source-stripe-crypto-onramp-kyc-integration.md.
- crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f uses November 2026 React Native EU onramp KYC and wallet ownership in wiki/sources/source-stripe-crypto-onramp-kyc-integration.md.
- crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0 uses November 2026 Web EU onramp KYC and wallet ownership in wiki/sources/source-stripe-crypto-onramp-kyc-integration.md.
- crypto-onramp-fee-subsidization uses November 2026 onramp fee subsidization in wiki/sources/source-stripe-crypto-onramp-fee-subsidization.md.
- crypto-onramp-kyc-integration-best-practices uses November 2026 onramp KYC step-up and failure recovery in wiki/sources/source-stripe-crypto-onramp-kyc-integration.md.
- crypto-onramp-upgrade-onramp-integration uses November 2026 legacy crypto onramp beta integration upgrade in wiki/sources/source-stripe-crypto-onramp-upgrade-onramp-integration.md.
- custom-objects uses November 2026 Stripe custom objects overview in wiki/sources/source-stripe-custom-objects.md.
- custom-objects-apps-and-workflows uses November 2026 Stripe custom objects in apps and workflows in wiki/sources/source-stripe-custom-objects-apps-and-workflows.md.
- custom-objects-dashboard uses November 2026 Stripe custom objects in Dashboard in wiki/sources/source-stripe-custom-objects-dashboard.md.
- custom-objects-define uses November 2026 defining Stripe custom objects in wiki/sources/source-stripe-custom-objects-define.md.
- custom-objects-events uses November 2026 Stripe custom object thin events in wiki/sources/source-stripe-custom-objects-events.md.
- custom-objects-get-started uses November 2026 Stripe custom objects getting started in wiki/sources/source-stripe-custom-objects-get-started.md.
- custom-objects-how-it-works uses November 2026 Stripe custom object architecture and compatibility in wiki/sources/source-stripe-custom-objects-how-it-works.md.
- custom-objects-limitations uses November 2026 Stripe custom object limits and limitations in wiki/sources/source-stripe-custom-objects-limitations.md.
- custom-objects-records uses November 2026 Stripe custom object records in wiki/sources/source-stripe-custom-objects-records.md.
- custom-objects-search uses November 2026 Stripe custom object Search v2 in wiki/sources/source-stripe-custom-objects-search.md.
- custom-objects-use-cases uses November 2026 Stripe custom object use and distribution in wiki/sources/source-stripe-custom-objects-use-cases.md.
- custom-objects-versioning uses November 2026 Stripe custom object schema versioning in wiki/sources/source-stripe-custom-objects-versioning.md.
- customer-management uses November 2026 Customer Portal overview in wiki/sources/source-stripe-customer-management.md.
- customer-management-activate-no-code-customer-portal uses November 2026 activating the no-code Customer Portal in wiki/sources/source-stripe-customer-management-activate-no-code-customer-portal.md.
- customer-management-cancellation-page uses November 2026 Customer Portal cancellation and retention settings in wiki/sources/source-stripe-api-customer-portal-configurations-object.md.
- customer-management-configure-portal uses November 2026 configuring Customer Portal in Dashboard in wiki/sources/source-stripe-customer-management-configure-portal.md.
- customer-management-integrate-customer-portal uses November 2026 Customer Portal integration in wiki/sources/source-stripe-customer-management-integrate-customer-portal.md.
- customer-management-pause-subscriptions uses November 2026 Customer Portal subscription self-pause in wiki/sources/source-stripe-subscriptions-pause.md.
- customer-management-portal-deep-links uses November 2026 Customer Portal deep links in wiki/sources/source-stripe-api-customer-portal-sessions-create.md.
- dashboard-basics uses November 2026 Stripe Web Dashboard basics in wiki/sources/source-stripe-dashboard-basics.md.
- dashboard-console uses November 2026 Stripe Dashboard Console in wiki/sources/source-stripe-dashboard-console.md.
- dashboard-mobile uses November 2026 Stripe Dashboard mobile app in wiki/sources/source-stripe-dashboard-mobile.md.
- dashboard-search uses November 2026 Stripe Dashboard search in wiki/sources/source-stripe-dashboard-search.md.
- data-access-data-in-warehouse uses November 2026 Stripe Data Pipeline warehouse access in wiki/sources/source-stripe-data-access-data-in-warehouse.md.
- data-access-data-in-warehouse-cloud-storage uses November 2026 Data Pipeline cloud storage exports in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage.md.
- data-access-data-in-warehouse-cloud-storage-aws-s3-storage uses November 2026 Data Pipeline delivery to Amazon S3 in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage.md.
- data-access-data-in-warehouse-cloud-storage-azure-blob-storage uses November 2026 Data Pipeline delivery to Azure Blob Storage in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage.md.
- data-access-data-in-warehouse-cloud-storage-connection uses November 2026 Data Pipeline cloud storage connection management in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-connection.md.
- data-access-data-in-warehouse-cloud-storage-file-organization uses November 2026 Data Pipeline cloud storage file organization in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization.md.
- data-access-data-in-warehouse-cloud-storage-google-cloud-storage uses November 2026 Data Pipeline delivery to Google Cloud Storage in wiki/sources/source-stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage.md.
- data-access-data-in-warehouse-data-warehouses uses November 2026 Data Pipeline cloud data warehouses in wiki/sources/source-stripe-data-access-data-in-warehouse-data-warehouses.md.
- data-analytics uses November 2026 Analytics API in wiki/sources/source-stripe-data-analytics.md.
- data-analytics-supported-metrics uses November 2026 supported Analytics API metrics in wiki/sources/source-stripe-data-analytics-supported-metrics.md.
- data-analyze-with-ai uses November 2026 analyzing Stripe data with AI in wiki/sources/source-stripe-data-analyze-with-ai.md.
- data-api uses November 2026 Stripe Data API overview in wiki/sources/source-stripe-data-api.md.
- data-api-query-runs uses November 2026 ad-hoc Data API Query Runs in wiki/sources/source-stripe-data-api-query-runs.md.
- data-api-reports uses November 2026 Data API Reports v2 in wiki/sources/source-stripe-data-api-reports.md.
- data-api-schemas uses November 2026 Data API schema discovery in wiki/sources/source-stripe-data-api-schemas.md.
- data-api-search uses November 2026 Data API resource search in wiki/sources/source-stripe-data-api-search.md.
- data-connect-analytical-data uses November 2026 Connect analytical data overview in wiki/sources/source-stripe-data-connect-analytical-data.md.
- data-connect-analytical-data-financial-summary uses November 2026 Connect analytical financial summary in wiki/sources/source-stripe-data-connect-analytical-data-financial-summary.md.
- data-connect-analytical-data-merchants uses November 2026 Connect analytical merchants data in wiki/sources/source-stripe-data-connect-analytical-data-merchants.md.
- data-connect-analytical-data-payments uses November 2026 Connect analytical payments data in wiki/sources/source-stripe-data-connect-analytical-data-payments.md.
- data-data-freshness uses November 2026 Stripe data freshness in wiki/sources/source-stripe-data-data-freshness.md.
- data-data-pipeline-data-freshness uses November 2026 Data Pipeline delivery freshness in wiki/sources/source-stripe-data-data-pipeline-data-freshness.md.
- data-data-pipeline-real-time-sync-to-postgres uses November 2026 hosted Data Pipeline real-time PostgreSQL sync in wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres.md.
- data-data-pipeline-real-time-sync-to-postgres-common-errors uses November 2026 hosted Data Pipeline PostgreSQL troubleshooting in wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors.md.
- data-data-pipeline-real-time-sync-to-postgres-configure uses November 2026 configuring hosted PostgreSQL Data Pipeline sync in wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure.md.
- data-data-pipeline-real-time-sync-to-postgres-schema uses November 2026 hosted Data Pipeline PostgreSQL schema in wiki/sources/source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema.md.
- data-export-customizations uses November 2026 Stripe Data Pipeline export customizations in wiki/sources/source-stripe-data-export-customizations.md.
- data-how-sigma-works uses November 2026 how Stripe Sigma works in wiki/sources/source-stripe-data-how-sigma-works.md.
- data-import-external-data-connectors-apple-app-store uses November 2026 Apple App Store financial report connector in wiki/sources/source-stripe-data-import-external-data-connectors-apple-app-store.md.
- data-import-external-data-connectors-google-play uses November 2026 Google Play Store external data connector in wiki/sources/source-stripe-data-import-external-data-connectors-google-play.md.
- data-import-external-data-connectors-s3 uses November 2026 Data Management inbound Amazon S3 connector in wiki/sources/source-stripe-data-import-external-data-connectors-s3.md.
- data-migrate-queries uses November 2026 Stripe Sigma query migration in wiki/sources/source-stripe-data-migrate-queries.md.
- data-privy-analytical-data uses November 2026 Privy analytical data in wiki/sources/source-stripe-data-privy-analytical-data.md.
- data-query-all-fees-data uses November 2026 querying Stripe itemized fees data in wiki/sources/source-stripe-data-query-all-fees-data.md.
- data-query-billing-data uses November 2026 querying Billing data with Sigma in wiki/sources/source-stripe-data-query-billing-data.md.
- data-query-connect-data uses November 2026 querying Connect data in wiki/sources/source-stripe-data-query-connect-data.md.

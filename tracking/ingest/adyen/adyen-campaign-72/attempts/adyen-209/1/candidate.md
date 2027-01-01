---
title: "Adyen transaction batch files through SFTP"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/batch-processing/advanced-sftp-batch-files"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/batch-processing/advanced-sftp-batch-files/2026-12-27.md"
  - "adyen/docs/development-resources/batch-processing/advanced-sftp-batch-files/2026-09-15.md"
tags: [adyen, batch-processing, sftp, pgp, file-transfer]
---

## Overview

Adyen’s 2026-12-27 guide covers bulk transaction requests through SFTP. Use separate files for each request type per merchant account. Multiple-account modifications require Support enablement. The guide leaves unresolved whether this changes the batch overview’s one-merchant-account-per-file limit. Refunds and failed-capture retries are examples, with no assurance that a particular retry is safe (lines 19–27).

## Key takeaways

For SFTP setup, send Support the Customer Area company account, external upload-server IPs, a 2048- or 4096-bit RSA SSH public key and technical contact details. Support confirms readiness (lines 29–38).

Use the Support-provided user and the appropriate host and port. Test uses sftp-test.adyen.com on 5892 and live uses sftp-live.adyen.com on 5631. Allowlist Adyen’s outgoing IP ranges in both environments. The former individual addresses still worked according to the guide but were deprecated pending announced removal (lines 40–56).

Encrypt inputs with Adyen’s PGP key before upload. Adyen signs results with its key. For optional result encryption, register your PGP public key with the Batch Files purpose (lines 58–71).

Rejection acknowledgments detail file errors. Possible causes include decryption or signature failures, an unconfigured signing key, a missing response-encryption public key despite optional registration, and unencrypted live card numbers. Neither upload nor acknowledgment establishes transaction success (lines 73–80).

> [!info] Documentation changes
> On 2026-09-15, the guide listed 213.52.172.120 and 147.12.18.50 for test and 82.199.87.148 for live host allowlisting (lines 44–54). On 2026-12-27, it deprecated all three and directed users to allowlist Adyen’s outgoing IP ranges in both environments. It said the addresses still worked and Adyen planned to announce and carry out removal, without giving a date (lines 44–56). Hosts, ports, Support-provided users and the separate requirement to supply external upload-server IPs remained unchanged (2026-09-15 lines 29–54 and 2026-12-27 lines 29–56). File composition, multiple-account enablement, PGP protection and rejection guidance also remained unchanged (2026-09-15 lines 19–27 and 56–78, 2026-12-27 lines 19–27 and 58–80).

## Related

- [[adyen]] · [[adyen-batch-processing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

> [!warning] Contradiction
> The batch overview says one transaction type for one merchant account per SFTP file. The SFTP guide says one request type per merchant account and mentions Support-enabled modifications for multiple merchant accounts, without defining whether the one-merchant-account-per-file layout changes. These dated statements remain unresolved; confirm the approved file composition with Adyen for that case. [[source-adyen-docs-development-resources-batch-processing]] [[source-adyen-docs-development-resources-batch-processing-advanced-sftp-batch-files]]

### Overview · 2026-09-15

This 2026-09-15 Adyen guide explains preparing and transferring **transaction batch files through SFTP** for bulk processing. It gives refunds and failed-capture retries as examples, not as automatic safe-retry instructions. The page metadata says last modified in 2020. SFTP transport, PGP protection, acknowledgment of rejection, and individual payment/modification outcomes are distinct; this guide does not prove that an uploaded request succeeded financially.

### Key takeaways · 2026-09-15

- The guide says a batch file holds one request type per merchant account and directs separate files for request types such as authorization, refund and capture. It also says Support can enable modifications for multiple merchant accounts. The parent [[source-adyen-docs-development-resources-batch-processing]] table states one request type and one merchant account per SFTP file; this page does not explain how a Support-enabled multi-account modification case changes file composition. Preserve that unresolved qualification.
- Adyen requires a secure SFTP channel and PGP data encryption. To provision an SFTP directory, the merchant sends Support its Customer Area company account, external upload-server IPs, an RSA SSH public key (2048 or 4096 bits), and technical contact details; Support responds when access is ready. The page lists distinct test and live hosts, ports, usernames and allowlist IPs. These are dated connection details to verify before actual use. See `SFTP configuration` and `Connecting to the SFTP server`.
- Encrypt each batch input file with Adyen's PGP key before upload. The page says Adyen signs the batch result file with its PGP key; registering the merchant's PGP public key is an optional extra so Adyen encrypts result files for that merchant. Registering it requires **Batch Files** as the key purpose. See `PGP encryption`.
- The troubleshooting section says a rejected file can yield a batch acknowledgment file with rejection details. It names decryption/signature or unconfigured-key issues, missing response-encryption public key, and an unencrypted file containing live card numbers as possible causes. A transport connection or acknowledgment is not a per-record financial result; result files and relevant later outcome signals must be assessed separately. See `PGP troubleshooting`.

### Detail locators · 2026-09-15

- `SFTP configuration`, lines 29–38: exact Support provisioning inputs and SSH key-size requirement.
- `Connecting to the SFTP server`, lines 40–54: test/live hosts, ports, Support-provided user formats and IP allowlists.
- `PGP encryption`, lines 56–69: input encryption, Adyen result signing, optional merchant-key result encryption and Customer Area key route.
- `PGP troubleshooting`, lines 71–78: acknowledgment-file link and file-level rejection examples; no per-transaction success semantics.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-batch-processing]]
- [[source-adyen-docs-development-resources-batch-processing]]
- [[source-adyen-docs-development-resources-batch-processing-advanced-sftp-batch-files-batch-acknowledgement-file]]

## Raw Sources

- [[raw/adyen/docs/development-resources/batch-processing/advanced-sftp-batch-files/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/batch-processing/advanced-sftp-batch-files/2026-09-15|Adyen SFTP batch-file guide, 2026-09-15 snapshot]]

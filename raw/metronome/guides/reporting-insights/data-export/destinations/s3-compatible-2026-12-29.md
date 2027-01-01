<!-- Source URL: https://docs.metronome.com/guides/reporting-insights/data-export/destinations/s3-compatible.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# S3 Compatible

Many object storage platforms offer "S3 compatibility" enabling writing to and reading from the object storage using the S3 protocol. The S3 protocol uses an HMAC key comprised of an access ID and a secret to authenticate and write data.

## Step 1: Create an HMAC Access ID and Secret

Consult your object storage platform's documentation to learn how to generate an HMAC Access ID and Secret.

## Step 2: Add your destination

Securely share your **bucket host**, **bucket name**, chosen **folder name**, **HMAC access ID**, and **HMAC secret** with us to complete the connection.

<!-- Source URL: https://docs.metronome.com/guides/platform-configuration/manage-support-contact.md -->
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

# Manage your support contact

Each Metronome account has one support contact. This is the person we'll reach out to about urgent account questions, API issues, escalations, and important support updates.

You can find the current contact in **Settings > Team**. Look for the **Support contact** label next to their name.

## Change the support contact

Account admins can choose a different active team member:

1. Go to **Settings > Team**.
2. Open the actions menu for the new contact.
3. Select **Set as support contact**.
4. Confirm the change.

> [!NOTE]
>
> Your account must always have a support contact. Before deactivating the current contact, choose someone else to replace them. You cannot choose someone whose invitation is pending or whose account has been deactivated.

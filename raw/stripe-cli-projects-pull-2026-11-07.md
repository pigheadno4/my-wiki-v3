<!-- Source URL: https://docs.stripe.com/cli/projects/pull -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## projects pull

Pull an existing Stripe Project into a new local directory. Creates local state files and writes a `.env` file populated with the project's credentials. Run this from an empty directory.

To find a project ID, run `stripe projects list`.

**Command:** `stripe projects pull`

### Arguments

- `<project-id>`
  The ID of the project to pull. Retrieve project IDs with `stripe projects list`.

### Examples

**Pull a project into a new directory**

```sh
stripe projects pull proj_abc123
```

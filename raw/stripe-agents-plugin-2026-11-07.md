<!-- Source URL: https://docs.stripe.com/agents/plugin -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Agent plugins for Stripe

Give your AI coding assistant Stripe's latest guidance and access to live account data.

Stripe’s agent plugins give your AI agent access to Stripe developer tools, live account data, and the latest skills and technical guidance. This context helps agents build and operate Stripe integrations faster and more accurately, while avoiding outdated APIs and common mistakes.

[Automatic plugin support](https://docs.stripe.com/agents/plugin.md#automatic) is available for Claude Code, Codex, Cursor, Grok, Kiro, and OpenClaw. You can manually add AI tooling for [other agents](https://docs.stripe.com/agents/plugin.md#other-agents).

## Install automatically 

Use the Stripe CLI [agent setup](https://docs.stripe.com/cli/agent/setup) command to automatically configure the relevant agent plugin:

```bash
npm install -g @stripe/cli@latest
stripe agent setup
```

This command automatically detects which agents you use, and runs the applicable commands.

## Manually install 

Alternatively, choose your AI agent and run the applicable command:

### Claude Code

Run the following command in your project directory:

```bash
claude plugin install stripe@anthropic-plugin-directory
```

### Codex

Run the following command in your project directory:

```bash
codex plugin add stripe@openai-curated
```

### Cursor

Run the following command in the Cursor chat:

```bash
/add-plugin stripe
```

### Grok

Run the following command in your project directory:

```bash
grok plugin install stripe --trust
```

### Kiro

Run the following command in the Kiro chat:

```bash
/powers install stripe
```

Alternatively, use the [Kiro installation link](https://kiro.dev/launch/powers/add/?name=stripe) to install the power.

### OpenClaw

Clone the plugin into a temporary directory, then install it. For example, to use `/tmp/stripe`, run:

```bash
git clone --branch plugins/agent-plugin --depth 1 https://github.com/stripe/ai.git /tmp/stripe
openclaw plugins install --force /tmp/stripe
```

### Other AI agents 

If there isn’t a Stripe plugin for your agent, run `stripe agent setup` to install [agent skills](https://docs.stripe.com/skills.md) for you. You can also manually set up the [Stripe MCP](https://docs.stripe.com/mcp.md#manual) server to give your agent access to live Stripe account data and supported actions.

## See also

- [Stripe MCP](https://docs.stripe.com/mcp.md)
- [Agent skills](https://docs.stripe.com/skills.md)

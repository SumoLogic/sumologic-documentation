---
slug: /dojo-ai/mcp-server
title: Sumo Logic MCP Server
sidebar_label: Sumo Logic MCP Server ✨
description: Connect your AI tools to Sumo Logic through MCP to query logs, manage insights, and investigate security incidents using plugins for Claude Code, GitHub Copilot, and more.
keywords:
  - mcp server
  - claude code
  - ai tools
  - log search
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import SumoAcademy from '../../reuse/sumo-logic-academy.md';
import Iframe from 'react-iframe';
import MSSPfeatureMgmt from '../../reuse/mssp-feat-mgmt.md';

<img src={useBaseUrl('img/icons/operations/mcp-server.png')} alt="MCP server icon" width="45"/>

The Sumo Logic MCP Server lets MCP clients (external AI models) connect to Sumo Logic to query logs, investigate security insights, manage alerts and dashboards, and more. Use natural language to bring Sumo Logic search, evidence, and platform context into the AI tools you already use, such as developer IDEs, security workflows, and enterprise AI platforms.

## At a glance

- **What it does**. Lets external AI clients query Sumo Logic logs, Cloud SIEM insights, alerts, and dashboards using natural language, through a set of MCP tools.
- **How it works**. MCP clients authenticate over OAuth 2.0 (CIMD recommended) and call MCP tools that are scoped to your Sumo Logic role permissions. MCP actions run in your own environment, not inside Sumo Logic's infrastructure, and your AI client determines what data it sends to its AI provider.
- **Supported deployments**. All commercial Sumo Logic deployments except Zurich and AWS European Sovereign Cloud. See [MCP server endpoints](#mcp-server-endpoints) for your deployment.
- **Subdomain endpoints**. Add your org's subdomain to the MCP server endpoint so CIMD clients go straight to your org's login page. See [How to use your org subdomain in the MCP server endpoint](#how-to-use-your-org-subdomain-in-mcp-server-endpoints).
- **Prerequisites**. An MCP-compatible client that supports HTTP/SSE transport and OAuth 2.0; MCP Server access enabled (on by default); CIMD enabled by an administrator (recommended).
- **Limitations**. Not intended for bulk data extraction, model training, or high-volume automated queries, and is subject to rate limits (4 requests per second, 10 concurrent).

:::note
Prefer a built-in conversational experience? Use [Mobot](/docs/dojo-ai/mobot), Sumo Logic's AI assistant, in the product or from your MCP client. See [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server).
:::

:::training Sumo Logic Academy

<SumoAcademy/>

* **Self-paced**. [Extending Sumo Logic with MCP, API and Terraform](https://learn.sumologic.com/extending-sumo-logic-with-mcp-api-terraform).
:::

## MCP server endpoints

Use the MCP server endpoint that matches your deployment. OAuth tokens are bound to a single Sumo Logic deployment, so a client that authenticated against one deployment cannot use the endpoint for another. To build the endpoint, add `mcp.` before your deployment domain and append `/mcp`.

If you sign in at `service.us2.sumologic.com`, your deployment domain is `us2.sumologic.com`.

| Deployment | Deployment domain | MCP server endpoint |
| :--- | :--- | :--- |
| US1 (US East, N. Virginia) | `sumologic.com` | `https://mcp.sumologic.com/mcp` |
| US2 (US West, Oregon) | `us2.sumologic.com` | `https://mcp.us2.sumologic.com/mcp` |
| EU (Ireland) | `eu.sumologic.com` | `https://mcp.eu.sumologic.com/mcp` |
| DE (Frankfurt) | `de.sumologic.com` | `https://mcp.de.sumologic.com/mcp` |
| JP (Asia Pacific, Tokyo) | `jp.sumologic.com` | `https://mcp.jp.sumologic.com/mcp` |
| AU (Asia Pacific, Sydney) | `au.sumologic.com` | `https://mcp.au.sumologic.com/mcp` |
| KR (Asia Pacific, Seoul) | `kr.sumologic.com` | `https://mcp.kr.sumologic.com/mcp` |
| CA (Canada, Central) | `ca.sumologic.com` | `https://mcp.ca.sumologic.com/mcp` |
| FED (US East, N. Virginia, FedRAMP) | `fed.sumologic.com` | `https://mcp.fed.sumologic.com/mcp` |
| CH (Switzerland, Zurich) | `ch.sumologic.com` | Not supported |
| ESC (AWS European Sovereign Cloud) | `esc.sumologic.com` | Not supported |

### How to use your org subdomain in MCP server endpoints

Add your org's [subdomain](/docs/manage/manage-subscription/create-and-manage-orgs/manage-org-settings/#set-up-a-customsubdomain) to the front of the MCP server endpoint so MCP clients that authenticate with [CIMD](#how-to-enable-cimd-for-mcp-clients) go straight to your org's login page instead of asking users to enter the subdomain first. This can be useful if your org signs in with SAML on a subdomain.

To build the endpoint, add `<subdomain>.` before `mcp.` in your deployment's endpoint from the [MCP server endpoints table](#mcp-server-endpoints). For example, if your subdomain is `acme` and your org is in US2 (US West, Oregon), use `https://acme.mcp.us2.sumologic.com/mcp`.

Subdomain endpoints are available in all deployments that support the MCP server.

## Requirements for MCP-compatible clients

The client must support remote HTTP/SSE transport and OAuth 2.0. For plugin-based setup guides for GitHub Copilot, Claude Code, Kiro, and other clients, see [Set Up MCP Clients for Sumo Logic](/docs/dojo-ai/mcp-server/mcp-server-client-setup).

CIMD ([Client ID Metadata Document](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/)) is the recommended authentication mechanism for MCP clients. To learn how CIMD works, see [client.dev](https://client.dev/); for how Sumo Logic implements OAuth 2.0 and CIMD, including how an administrator enables it, see [OAuth Client Setup](/docs/manage/security/oauth#enable-cimd).

The MCP server publishes `scopes_supported` in its OAuth Protected Resource Metadata (for example, `https://mcp.sumologic.com/.well-known/oauth-protected-resource` for the US1 deployment). A properly implemented client uses this list to request only MCP-relevant scopes during authorization, instead of every scope available in your org, so the resulting access token is limited to that smaller set.

The MCP server also works behind gateway aggregators, such as AWS Bedrock AgentCore Gateway, that connect to multiple MCP servers through a single endpoint. Configure the gateway's OAuth client using the [Client Credentials flow](/docs/manage/security/oauth#client-credentials-flow). If the gateway target fails with an error resembling `Error parsing ClientCredentials response`, check that its credential provider config explicitly sets `grantType: CLIENT_CREDENTIALS`.

For client compatibility questions, contact [Sumo Logic Support](https://support.sumologic.com/support/s).

:::training Micro Lesson

Watch this micro lesson to learn how to connect an MCP-compatible AI client, such as Claude Code or GitHub Copilot, to Sumo Logic. This brings Sumo Logic data and functionality into your AI-driven tools to support agentic AI workflows for your organization.

<Iframe url="https://fast.wistia.net/embed/iframe/ej2qcjc6l7?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Using the Sumo Logic MCP Server"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

## How to enable or disable the MCP server

### Feature Management

MCP server access is enabled by default. An administrator can turn it on or off for your entire organization.

1. In the main Sumo Logic menu, select **Administration** > **Account** > **Feature Management**.
1. In the **MCP Server access** row, use the **Enabled** toggle to turn the MCP server on or off.<br/><img src={useBaseUrl('img/dojo-ai/feature-management.png')} alt="Feature Management page showing the AI features, MCP Server access, Dojo AI role-based access, and Data Masking toggles" style={{border: '1px solid gray'}} width="800" />

<MSSPfeatureMgmt/>

Enabling MCP Server access makes the server available for connection. Clients still authenticate with OAuth 2.0, and CIMD is enabled separately on the Policies page. See the prerequisites in [At a glance](#at-a-glance) and [How to enable CIMD for MCP clients](#how-to-enable-cimd-for-mcp-clients).

Disabling the MCP server prevents MCP clients from connecting, but does not delete any data. MCP Server access is a separate setting from the **AI features** toggle, which governs Mobot, Parse Assist, Dojo Studio, and all agents, so you can enable or disable the MCP server independently of those capabilities.

## How to enable CIMD for MCP clients

CIMD is the recommended authentication mechanism for MCP clients and is disabled by default. An administrator needs to enable it for your organization before clients can authenticate.

1. In the main Sumo Logic menu, select **Administration**, and then under **Account Security Settings** select **Policies**. You can also use the search bar at the top of the screen and enter **Policies**.
1. Select the **Enable CIMD Clients** check box.<br/><img src={useBaseUrl('img/api/mcp/enable-cimd-policies.png')} alt="Policies page showing the Enable CIMD Clients and Restrict to pre-registered clients only check boxes selected under OAuth Clients" style={{border: '1px solid gray'}} width="800" />

To allow only specific MCP clients, select **Restrict to pre-registered clients only** under **OAuth Clients**, and then manually create a CIMD client for each MCP client you want to allow. For steps and CIMD URLs for common clients, see [Manually create a CIMD client](/docs/manage/security/oauth#manually-create-a-cimd-client).

For how Sumo Logic implements OAuth 2.0 and CIMD in more detail, see [OAuth Client Setup](/docs/manage/security/oauth#enable-cimd).

## How to securely set up MCP OAuth clients

By default, Sumo Logic creates a CIMD client the first time a user connects with a new client metadata URL, and that client has all scopes. To control which MCP clients can connect and what they can do, an administrator can create each client in advance with only the scopes it needs.

1. In the main Sumo Logic menu, select **Administration**, and then under **Account** select **Feature Management**. Confirm that the **MCP Server access** toggle is set to **Enabled**.
1. Go to **Administration** > **Account Security Settings** > **Policies**.
1. Under **OAuth Clients**, select the **Enable CIMD Clients** and **Restrict to pre-registered clients only** check boxes, and then click **Save**.
1. Go to **Administration** > **Account Security Settings** > **OAuth Clients**, and click **+ Add OAuth Client**.
1. For **Client Type**, select **CIMD Authorization Code**.
1. For **Client ID URL**, enter the URL of the client's metadata document. See [CIMD URLs for common clients](/docs/manage/security/oauth#manually-create-a-cimd-client).
1. Under **Scopes**, click **Apply MCP Scopes**.
1. Review the selected scopes, clear any that the client does not need, and then click **Save**.

If your organization already has CIMD clients, [review and edit their scopes](/docs/manage/security/oauth#edit-cimd-scopes).

### What permissions does an MCP access token have?

The effective permissions of a token are the intersection of:

* The scopes configured on the OAuth client.
* The roles of the user who authorizes the client (role-based access control).
* The scopes requested during authorization.

A few scopes are granted whenever they are configured on the client, regardless of the user's role. See [How permissions work](/docs/manage/security/oauth#how-permissions-work).

## How to switch Sumo Logic organizations

If you connected with Claude Code, you can switch to a different Sumo Logic org as follows:
1. In Claude Code, run `/mcp`.
1. Select **sumo-logic** > **Clear authentication**.
1. Select **Authenticate** and log in to the new org.

:::note
If you previously granted consent for an org, you will not be prompted again. To revoke consent, go to your Sumo Logic user settings and remove the app under **Personal Authorized Apps** (next to Personal Access Tokens).
:::

## How to set up MCP without CIMD

CIMD is the default, recommended setup for most MCP server users. If your MCP client does not support CIMD, you'll need to connect with a manually created, pre-registered OAuth client instead. Sumo Logic supports two OAuth 2.0 flows for this:

* **Authorization Code with a pre-registered client**. Best for interactive clients that handle browser-based login. Follow the steps below to create the client, or see [Authorization Code flow](/docs/manage/security/oauth#authorization-code-flow) for details.
* **Client Credentials**. Best for service-to-service or automated clients with no interactive user. See [Client Credentials flow](/docs/manage/security/oauth#client-credentials-flow) to set it up with a service account.

:::info Required permissions
Both require the **Sumo Logic Administrator role** to create the OAuth client and its [OAuth credentials](/docs/manage/security/oauth) (a client ID and client secret).
:::

## How to create an OAuth client

1. In Sumo Logic, go to **Administration** > **Security** > **OAuth Clients**.
1. Click **+ Add OAuth Client**.
   * Enter a **Name**.
   * For **Client Type**, select **Authorization Code**.
   * For **Redirect URI**, enter:
      ```
      http://localhost/callback
      ```
   * Select your **Service Account** from the dropdown.
   * Optionally, add a **Description**.
   * Under **Scopes**, leave every checkbox unchecked to grant access to all scopes, or select specific scopes to restrict the client's access. See [What MCP tools are available?](#what-mcp-tools-are-available) for the scope each tool requires.
   * Click **Save**.
1. Copy the **Client ID** and **Client Secret**. You'll use these in the next step.

## How to register the MCP server

1. Open a Terminal window (not inside a Claude Code session) and copy one of the snippets below, replacing `<client-id>` with the Client ID from the [OAuth client you created above](#how-to-create-an-oauth-client), and replacing `<mcp-server-endpoint>` with your [Sumo Logic deployment's MCP server endpoint](#mcp-server-endpoints).
   * **User scope** (available in all directories, recommended).
     ```bash
     claude mcp add --transport http \
       --scope user \
       --client-id "<client-id>" --client-secret \
       sumo-logic "<mcp-server-endpoint>"
     ```
   * **Project scope** (available only in the current directory, writes to `.mcp.json`).
     ```bash
     claude mcp add --transport http \
       --scope project \
       --client-id "<client-id>" --client-secret \
       sumo-logic "<mcp-server-endpoint>"
     ```
1. Run one of the above commands. Claude Code then prompts you to enter the client secret securely.
1. Launch Claude Code, run `/mcp`, and authenticate. For other clients, see [Set Up MCP Clients for Sumo Logic](/docs/dojo-ai/mcp-server/mcp-server-client-setup).

:::note
Recent VS Code releases do not work with explicit client credentials. Use the default CIMD setup above for VS Code.
:::

## What MCP tools are available?

Our MCP server provides access to Sumo Logic through these tool categories:
* **Utility tools**. Discover relevant tools based on context.
* **Alerts management**. Search and retrieve alerts.
* **Dashboard management**. Create, retrieve, and update dashboards.
* **Cloud SIEM**. Manage insights, detection rules, and status updates.
* **Log search**. Run log search queries and retrieve results.
* **Discovery**. List custom fields, field extraction rules, and partitions to help scope log searches.
* **Mobot**. Start, monitor, and cancel Mobot investigations, and respond to human-in-the-loop approval requests. See [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server).

All tools respect your Sumo Logic permission controls and access policies. See [Role capabilities](/docs/manage/users-roles/roles/role-capabilities) for details on each required scope.

The tools your MCP client reports as available are filtered by the scopes in your OAuth access token, which map to your role's Sumo Logic capabilities. For example, if your role doesn't include View Cloud SIEM Enterprise (`viewCse`), Cloud SIEM tools don't appear in your client's tool list; if it doesn't include View Partitions (`viewPartitions`), the partition discovery tool doesn't appear. If a tool you expect to see is missing, confirm your role includes the required scope listed in the tables below.

A few scopes are granted regardless of user role, so tools that require only those scopes appear for everyone. See [How permissions work](/docs/manage/security/oauth#how-permissions-work) for the list and how to restrict them.

:::note
Tool filtering is based on role permissions, not org licensing. If a capability is not licensed for your org (for example, Cloud SIEM), its tools may still appear in your client's tool list even though calling them fails.
:::

### Utility tools

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `x_amz_bedrock_agentcore_search` | Search/filter the available tools by context. | N/A |

### Alerts management

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `alertsReadById` | Get an alert or folder by ID. | View Alerts (`viewAlerts`) |
| `alertsSearch`   | Search alerts by status, severity, monitor name, mute status, and more. | View Alerts (`viewAlerts`) |

#### Example prompts

* `Show me all active alerts from the last 24 hours`
* `Find all alerts triggered by monitor <name> in the last 7 days`

### Dashboard management

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `createDashboard` | Create a new dashboard. | Manage Library (`manageLibrary`) |
| `getDashboard`    | Get a dashboard by ID. | View Library (`viewLibrary`) |
| `listDashboards`  | List all dashboards. | View Library (`viewLibrary`) |
| `updateDashboard` | Update a dashboard by ID. | Manage Library (`manageLibrary`) |

#### Example prompts

* `Create a new dashboard called "System Overview" that uses the previous query to power a dashboard panel called "Total Log Count Per Minute"`
* `Add a second panel called "Error Logs Count Per Minute" that is a similar query but only has logs in it that contain the keyword "error" in them`

### Cloud SIEM

#### Insights

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `getAllInsights`        | Get all insights (paginated via token). | View Cloud SIEM Enterprise (`viewCse`) |
| `getInsight`            | Get a single insight by ID, including signals, artifacts, and entity details. | View Cloud SIEM Enterprise (`viewCse`) |
| `getInsights`           | Get insights with filtering by severity, status, assignee, entity, confidence, tags, and more. | View Cloud SIEM Enterprise (`viewCse`) |
| `updateInsightAssignee` | Update the assignee of an insight. | View Cloud SIEM Enterprise, Manage Insight Assignee (`viewCse`, `cseManageInsightAssignee`) |
| `updateInsightStatus`   | Update the status of an insight. | View Cloud SIEM Enterprise, Manage Insight Status (`viewCse`, `cseManageInsightStatus`) |

#### Detection rules

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `createTemplatedMatchRule` | Create a new match rule. | View Cloud SIEM Enterprise, Manage Rules (`viewCse`, `cseManageRules`) |
| `createThresholdRule`      | Create a new threshold rule. | View Cloud SIEM Enterprise, Manage Rules (`viewCse`, `cseManageRules`) |
| `getRule`                  | Get a single rule by ID with optional tuning expressions. | View Cloud SIEM Enterprise, View Rules (`viewCse`, `cseViewRules`) |
| `getRules`                 | Get rules with filtering by category, enabled status, rule source, score, severity, stream, tags, and more. | View Cloud SIEM Enterprise, View Rules (`viewCse`, `cseViewRules`) |

#### Example prompts

* `Show me insight <id>, including its signals and involved entities`
* `Find all critical insights that are still open`
* `Update INSIGHT-1234 status to In Progress`
* `Create a threshold rule that fires when more than 10 failed logins occur within 5 minutes`
* `Show me all rules in the authentication category`
* `Get details for rule ID <id>`
* `List all rules that have fired in the last 7 days`

### Log search

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `runLogSearch` | Run a log search query over a time range and return aggregated records or raw messages. | Run Log Search (`runLogSearch`) |

:::note
Before running an unscoped query, the model first calls the Discovery tools below to identify a relevant `_sourceCategory`, then runs a small scoped sample query to confirm the source and discover `_collector` values. Queries over 30 minutes without a `_sourceCategory`, `_collector`, `_index`, or `_view` filter are rejected.
:::

#### Example prompts

* `Run a log search for the last 5 minutes across all of my data that counts the data by 1-minute buckets and plots the result as a line graph`
* `Run a 2-day search on _sourcecategory=*proofpoint*, count by recipient and senderip`

### Discovery

| Tool | Description | Required scope |
| :--- | :---------- | :-------------- |
| `listCustomFields`    | List all custom fields configured in your account. | View Fields (`viewFields`) |
| `listExtractionRules` | List field extraction rules. | View Field Extraction Rules (`viewFieldExtractionRules`) |
| `listPartitions`      | List partitions in the organization, with filters for analytics tier and active status. | View Partitions (`viewPartitions`) |

#### Example prompts

* `What partitions and field extraction rules exist for security logs?`
* `List all active partitions in the frequent tier`

### Mobot

| Tool | Description |
| :--- | :---------- |
| `mobot_invoke` | Start a Mobot investigation, or continue an existing conversation. |
| `mobot_poll` | Check the status of an in-progress Mobot investigation and retrieve the result. |
| `mobot_cancel` | Cancel a Mobot investigation that is in progress. |
| `submit_hitl_feedback` | Approve or reject a Mobot step that is paused for human review. |

Your MCP client calls these tools for you. For routing, plugin setup, rate limits, and audit logging, see [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server).

#### Example prompts

* `Investigate why errors are spiking in the checkout service`
* `/sumologic-mcp:mobot What is causing high latency in my API gateway?`

## Improve investigations with the sumo-investigator skill

A skill gives an AI agent standing instructions and workflow context that persist across every conversation, so you do not need to repeat detailed prompting each time you ask a question. For Claude Code, a skill is a folder containing a `SKILL.md` file that documents how to approach a class of tasks, in this case, investigating Sumo Logic data through the MCP server's tools.

Claude Code can invoke a skill in two ways:
* **Automatically**. Claude matches your question against the `description` and `when_to_use` context defined in the skill's frontmatter and invokes the skill without you needing to reference it directly.
* **Explicitly**. Type a slash command that matches the skill's folder name, for example, `/sumo-investigator`.

The sumo-investigator skill is a starting point based on Sumo Logic's internal testing of MCP tool workflows. It defines the agent's tool-use workflow (discover → sample → target) for log searches, plus guidance for triaging alerts, insights, and detection rules. Treat it as a foundation you can customize for your environment, or use as a model for additional skills of your own.

:::note
The Sumo Logic plugins for GitHub Copilot and Claude already include this skill, so you do not need to install it yourself. Follow these steps only if your MCP client does not have a Sumo Logic plugin. For client-specific setup, see [Set Up MCP Clients for Sumo Logic](/docs/dojo-ai/mcp-server/mcp-server-client-setup).
:::

The skill is maintained in the [sumologic-ai-plugins](https://github.com/SumoLogic/sumologic-ai-plugins/tree/main/skills/sumo-investigator) repository on GitHub, so it stays in sync with the MCP server as tools are added, removed, or renamed.

1. Get the whole `sumo-investigator` folder, including its `references` folder, from the [sumologic-ai-plugins repository](https://github.com/SumoLogic/sumologic-ai-plugins/tree/main/skills/sumo-investigator). Clone the repository or download it as a ZIP file (**Code** > **Download ZIP**), and copy the `skills/sumo-investigator` folder.
1. In Claude Code, locate your skills directory: `.claude/skills/` for a project-specific skill available only in the current directory, or `~/.claude/skills/` to make it available across all projects. Copy the folder you downloaded into that directory. The result should be `.claude/skills/sumo-investigator/SKILL.md` and `.claude/skills/sumo-investigator/references/` (or the equivalent paths under `~/.claude/skills/`).
1. If this is the first skill you've added, restart Claude Code so it picks up the new skills directory. Otherwise, run `/mcp` to confirm the Sumo Logic MCP server is still connected.
1. Invoke the skill automatically by asking an investigation question, or explicitly with `/sumo-investigator`.

For more information about configuring, managing, and distributing skills, see [Extend Claude with skills](https://code.claude.com/docs/en/skills) in the Claude Code documentation.

## Example workflows

These prompts demonstrate multi-step investigations that chain multiple tools together in a single session.

### Triage and investigation

* `Show me all critical insights from the last 7 days that are still open, then tell me which involved entities appear most frequently.`

* `Get insight <id>, show me its signals and involved entities, then run a log search for that IP address in the last 24 hours to find raw events.`

* `Find all insights assigned to <username> that are in-progress, and list any created more than 3 days ago.`

### Threat hunting

* `Search logs for any outbound connections to port 4444 in the last 48 hours, extract the source hostnames, then check if any of those hostnames appear as entities in open insights.`

* `Find all insights tagged 'ransomware' or 'lateral-movement' from the past 30 days, get the signals for each, and run a log search aggregating activity by user account involved.`

* `Look up all insights where entity type is 'username' and the value contains 'svc-' (service accounts), then search logs for those accounts' authentication events in the last week.`

### Incident response

* `Get insight <id>, pull its full signal list and all involved entities, then search raw logs for each entity in the last 6 hours.`

* `Find all insights that were closed as 'False Positive' in the last 30 days, group them by rule ID, and search logs to see if those same patterns are still occurring today.`

* `Get insight <id> and search logs for the 30-minute window around when it was first created.`

### Escalation and assignment

* `Find all unassigned high-severity insights and assign them to <username>.`

* `Find all insights that have been sitting in 'in progress' status for more than 7 days, list them with assignee names, and reassign any unowned ones to <team>.`

### Situational awareness

* `List all triggered critical alerts right now, then search logs for the top affected source IP to see what it's been doing.`

* `Summarize all insights created in the last 24 hours: how many per severity, which entities are involved, and who they're assigned to.`

* `Show me all triggered critical alerts from the last hour, and check if their source entities also appear in open insights.`

### Entity-centric investigation

* `Given IP address <x.x.x.x>, find all insights where it appears as an entity, then search logs for its full activity in the last 24 hours.`

* `Find the most active entity by insight count in the last 14 days, get all its insights with full signal details, then build a timeline dashboard of its activity.`

* `Look up insights for hostname <server-name>, then search logs for any privilege escalation events on that host in the same timeframe.`

### Alert and monitor deep dives

* `Find all alerts from monitor <name>, then search logs during the last trigger window to determine if it's noisy or legitimate.`

* `Find all muted monitors with active Critical alerts, then search logs to see if the underlying condition has actually resolved.`

### Cross-tool correlation

* `Find all alerts that fired in the last hour, check if any of them are related to existing open insights, and for those that aren't, search logs to determine if a new insight should be escalated manually.`

* `Compare insight volume week-over-week: pull insights from the last 7 days vs the 7 days before that, broken down by severity, and identify any rules that are newly firing this week.`

* `Get all Critical and High insights from today, and for any with no assignee, assign them to <team>.`

### Team operations and reporting

* `Find all open insights assigned to the security team and show the oldest unresolved one.`

* `Generate a weekly report: count insights by severity and status, show the top 5 most triggered monitors from alerts, and list the 3 most common entity types involved in new insights.`

### Dashboard and data

* `Search for the top 10 source IPs generating authentication errors in the last hour, then create a dashboard panel showing those results.`

* `Get the current SIEM overview dashboard, add a new panel for open Critical insights count, and save it.`

### Detection rule management

* `List all enabled threshold rules and show me which ones have the highest signal counts in the last 7 days.`

* `Find all rules in the 'lateral-movement' category and check if any are disabled.`

* `Create a new match rule that detects SSH brute force attempts by looking for more than 5 failed SSH authentication events from the same source IP within 10 minutes.`

* `Get all rules tagged 'ransomware' and flag any that haven't fired in 30 days.`

* `Find all custom rules (ruleSource = 'custom'), get their details including tuning expressions, and create a summary report of which ones are actively generating insights.`

## Usage guidance and cost controls

### When to use MCP

Use MCP for:
* Conversational investigations.
* Multi-step workflows.
* Agent-to-agent communication.

Do not use MCP for:
* Bulk data extraction (use the [Search Job API](/docs/api/search-job) instead).
* Model training.
* High-volume automated queries.

### What drives MCP cost?

MCP endpoints are cost-amplifying by design. A single conversational request can trigger multiple agent steps, tool calls, retries, and retrieval operations. Valid requests that appear reasonable can generate significantly higher costs than anticipated, particularly when:

* Queries trigger broad semantic searches with high retrieval limits.
* Requests induce multi-step reasoning or planning workflows.
* Tool calls fail and trigger automatic retries.
* Workflows continue executing after client disconnect.

MCP is designed for conversational, agent-level interaction where cost per request is understood and monitored. For raw data access or high-volume operations, standard APIs remain more efficient and cost-effective.

:::note
If you are on [Flex pricing](/docs/manage/partitions/flex), cost-amplifying patterns in log search tool calls, such as broad queries, multi-step investigations, and retries, translate directly into scan costs. Monitor usage closely when connecting MCP clients to a Flex account.
:::

For detailed guidance on securing MCP against cost-based attacks, see our blog post: [Token Torching: How I'd burn your AI budget (so you can fix it)](https://www.sumologic.com/blog/token-torching-ai-attack).

## What are the MCP server rate limits?

The Sumo Logic MCP server applies rate limits to keep the platform reliable and ensure fair access for all customers. Your use of the MCP server is subject to Sumo Logic's [standard API rate limits](/docs/api/about-apis/authentication-and-endpoints/#rate-limiting): 4 requests per second per user and 10 concurrent in-flight requests per access key. MCP requests count toward these account-wide limits, along with your other API usage.

| Limit | Scope | Value |
| :--- | :--- | :--- |
| Requests per second | Per user | 4 requests per second |
| Concurrent in-flight requests | Per access key | 10 requests |
| Log search timeout | Per search call (MCP only) | 2 minutes |

### How do the rate limits work?

Two controls do different things:
* **Requests per second (4 per second)**. How many new requests you can start each second. When you exceed it, new requests are rejected until the rate drops.
* **Concurrent in-flight requests (10)**. How many requests can be in progress at the same time. Even at a safe per-second rate, if requests stay open faster than they finish, you can reach this cap.

Log search runs as a single request: you send a query and get the results back. Like every tool, it counts toward your overall request limits. A search can run for up to 2 minutes, which is the gateway timeout for the synchronous call. Most searches finish well within this, but searches over wide time ranges or broad data scopes can reach it. If a search times out, the tool returns an error stating that the time limit was exceeded, with guidance to retry using a smaller time range or more specific source categories, so an agent can adjust its query and try again.

### How to handle rate limits

When you exceed a limit, the server returns an `HTTP 429 (Too Many Requests)` response with a `Retry-After` header (for example, `Retry-After: 1`). You'll see these errors in your MCP client, measured as an average over a short window, when:
* An agent sends more than 4 requests per second through your MCP connection without pausing between calls.
* More than 10 of a user's requests are in progress at the same time.

A log search that runs longer than 2 minutes returns a separate timeout error, not a rate-limit error. Retry it with a narrower time range or tighter source scope.

To stay within the limits, your MCP client should:
* **Back off and retry**. Retry after a short delay, increasing the wait on repeated 429 responses (exponential backoff).
* **Pace requests**. Space out or batch calls instead of sending them in a tight loop.
* **Scope searches**. Narrow log searches by source category and time range to reduce both load and the chance of a timeout.

:::note
Rate limits may be increased for customers with higher needs. Contact your Sumo Logic account representative. Sumo Logic may adjust these rate limits over time.
:::

## How does Sumo Logic secure MCP access?

* **Permissioned access**. All integrations occur through secure, controlled interfaces.
* **Customer control**. You retain full control over how your data is accessed and used by connected AI tools.
* **No model training**. Customer data is never used to train AI models.
* **Audit trails**. All MCP interactions are logged for compliance and security review.
* **Multi-tenant isolation**. Tenant-level security controls are enforced at the gateway.

### IP allowlisting and MCP tools

All MCP tools forward your original client IP to Sumo Logic, so IP allowlisting works consistently across all tools, including log search (`runLogSearch`) and [Mobot](/docs/dojo-ai/mobot).

## Troubleshooting

### MCP tool calls fail with 401 Request blocked by IP allowlist policy

#### Symptom

One or more MCP tool calls fail with `401 "Request blocked by IP allowlist policy"`.

#### Cause

Your org has an IP allowlist configured and the client IP making the MCP request is not on it.

#### Resolution

1. Confirm your client's IP address is included in your org's IP allowlist. See [Create an Allowlist for IP or CIDR Addresses](/docs/manage/security/create-allowlist-ip-cidr-addresses/).
1. If the IP is already allowlisted and calls are still failing, note the exact error text, the failing tool name, and the time of failure in UTC.
1. Contact [Sumo Logic Support](https://support.sumologic.com/support/s) with those details and your deployment region.

## FAQ

### Can MCP handle multiple operations in a single request?

Yes. MCP supports multi-tool calls within a single conversational interaction.

### How does MCP affect my Sumo Logic usage?

MCP-triggered actions can consume Sumo Logic resources in the same way equivalent UI or API actions do. For example, if an AI client uses MCP to run a log search, that search may consume search resources.

:::note
For bulk data retrieval or model training, the [Search Job API](/docs/api/search-job) remains the preferred option.
:::

### Where does my agent run?

Agents connected via MCP run in your own environment, not within Sumo Logic infrastructure.

### What happens if you disable the MCP server?

MCP clients can no longer connect, but no data is deleted. Disabling MCP Server access does not affect Mobot, Parse Assist, or the agents, since they are controlled by the **AI features** toggle.

### Is customer data used to train AI models?

No. Sumo Logic never uses customer data to train AI models, regardless of which MCP tools or clients you connect.

### Can I use my org subdomain in the MCP server endpoint?

Yes. Add your subdomain to the front of your deployment's MCP server endpoint, for example `https://<subdomain>.mcp.us2.sumologic.com/mcp`. MCP clients that authenticate with CIMD then go directly to your org's login page instead of asking users to enter the subdomain first. See [How to use your org subdomain in the MCP server endpoint](#how-to-use-your-org-subdomain-in-mcp-server-endpoints).

### What client authentication does MCP require?

MCP clients authenticate with OAuth 2.0. CIMD is the recommended mechanism and requires no manually created credentials; clients that don't support CIMD can connect with a manually created, pre-registered OAuth client instead.

### Why does an MCP tool call fail with 401 Request blocked by IP allowlist policy?

Your org has an IP allowlist configured and the client IP making the request is not on it. Check that your client's IP is included in your allowlist. See [MCP tool calls fail with 401 Request blocked by IP allowlist policy](#mcp-tool-calls-fail-with-401-request-blocked-by-ip-allowlist-policy) for troubleshooting steps.

### What is MCP?

Model Context Protocol (MCP) is a protocol that lets AI clients connect to external tools and data sources. The Sumo Logic MCP server lets MCP-compatible clients, such as Claude Code, query your logs, investigate Cloud SIEM insights, and manage alerts and dashboards using natural language.

### Which observability or SIEM tools have an MCP server?

Sumo Logic provides an MCP server for log search, Cloud SIEM insights, alerts, and dashboards. It's available in all commercial Sumo Logic deployments except Zurich and AWS European Sovereign Cloud, including the FedRAMP deployment. See the [MCP server endpoints](#mcp-server-endpoints).

### How do autonomous agents connect to the MCP server?

The agent needs an MCP client that supports HTTP/SSE transport and OAuth 2.0. Clients that support CIMD can connect directly. Clients that don't can use a pre-registered OAuth client with the Authorization Code or Client Credentials flow. See [OAuth clients](/docs/manage/security/oauth/).

### How do I secure access to the Sumo Logic MCP server?

Access uses OAuth 2.0, and tools are scoped to the connecting user's role permissions. Administrators control whether CIMD clients are allowed and can restrict access to pre-registered clients only, and an IP allowlist policy applies to MCP requests. See [How to securely set up MCP OAuth clients](#how-to-securely-set-up-mcp-oauth-clients), [OAuth clients](/docs/manage/security/oauth/), and [How does Sumo Logic secure MCP access?](#how-does-sumo-logic-secure-mcp-access).

### How do I build guardrails for agents using MCP?

Use OAuth scopes and role permissions to limit which tools an agent can call. Remove scopes you do not want the client to have, and use a dedicated role for the client's user or service account. Rate limits of 4 requests per second per user and 10 concurrent requests per access key also cap how fast an agent can act. See [What are the MCP server rate limits?](#what-are-the-mcp-server-rate-limits).

### Can MCP servers or agents access data they should not?

Access is limited to what the user's roles and the OAuth client's scopes allow. Effective permissions are the intersection of the two, and the MCP server hides tools that require a scope the client doesn't have. See [How permissions work](/docs/manage/security/oauth/#how-permissions-work).

### How do I limit what an autonomous agent can do through MCP?

Configure the agent's OAuth client with only the scopes it needs. An administrator can [edit a CIMD client's scopes](/docs/manage/security/oauth/#edit-cimd-scopes) at any time, and users can [clear scopes on the consent page](/docs/manage/security/oauth/#clear-scopes-on-the-consent-page) when they authorize a client. The role of the user or service account further limits what the agent can do.

### Can I set permissions per agent for MCP tools?

Yes. Permissions are set per OAuth client, so each agent that uses its own client can have its own scopes. The agent's effective permissions are limited by those scopes and by the roles of the user or service account it runs as. See [How permissions work](/docs/manage/security/oauth/#how-permissions-work).

### What are the security considerations for MCP servers?

Review the scopes you grant each client, the roles of the connecting users or service accounts, whether to restrict CIMD to pre-registered clients, and your IP allowlist. See [How do I secure access to the Sumo Logic MCP server?](#how-do-i-secure-access-to-the-sumo-logic-mcp-server) and [How do I build guardrails for agents using MCP?](#how-do-i-build-guardrails-for-agents-using-mcp). Also review the [rate limits](#what-are-the-mcp-server-rate-limits) and the [limitations](#at-a-glance), because the server is not intended for bulk data extraction.

## Additional resources

* [DojoAI](https://www.sumologic.com/solutions/dojo-ai)
* [Skills vs. MCP: You’re probably reaching for the wrong one | Sumo Logic Blog](https://www.sumologic.com/blog/skills-vs-model-context-protocol-mcp)
* [Token Torching: How I’d burn your AI budget (so you can fix it) | Sumo Logic Blog](https://www.sumologic.com/blog/token-torching-ai-attack)
* [Closing the AI compliance and visibility gap: Integrate the Claude Compliance API with Sumo Logic | Sumo Logic Blog](https://www.sumologic.com/blog/sumo-logic-claude-compliance-api-integration)

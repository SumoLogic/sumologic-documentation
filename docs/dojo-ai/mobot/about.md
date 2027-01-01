---
id: about
title: About Mobot ✨
description: Troubleshoot logs, create monitors and dashboards, and learn the platform using plain-language questions with Mobot, Sumo Logic's AI assistant.
keywords:
  - mobot
  - dojoai
  - ai assistant
  - agent
  - log analysis
  - log troubleshooting
  - unstructured logs
  - soc analyst
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import SumoAcademy from '../../reuse/sumo-logic-academy.md';
import Iframe from 'react-iframe';
import MSSPfeatureMgmt from '../../reuse/mssp-feat-mgmt.md';
import ConvPlaybookLimits from '../../reuse/conv-playbook-limits.md';

Mobot is Sumo Logic's conversational AI interface, and the single place to work with AI agents in Sumo Logic. You can reach it from anywhere in the platform:

* **Full page**. Click **Mobot** in the left navigation for an expanded, dedicated workspace.
* **Sidebar**. Click **Ask Mobot** in the top navigation bar to get guidance beside the page you are working on. See [Mobot Sidebar (Extended Preview)](/docs/dojo-ai/mobot/mobot-sidebar-preview).

<!-- CONFIRM with PM: Confluence says the sidebar is "in Preview". The sidebar page says Extended Preview. -->

In a single conversation, the Personal Assistant determines whether you have a log data or a how-to question and responds accordingly. For log data questions, it identifies relevant sources, correlates information across logs, and returns inline results with anomaly callouts and suggested next steps. For how-to questions, it provides structured answers and reference links from Sumo Logic documentation. Conversation context lets you refine, pivot, and dig deeper without starting over.

<img src={useBaseUrl('img/dojo-ai/mobot/general-tab.png')} alt="Mobot welcome screen with example prompts grouped by General, Security, Observability, and Administration" style={{border: '1px solid gray'}} width="700" />

## Use cases

* **Security**. Investigate login attempts, data exfiltration, and threat intelligence matches. For example, `Have any IPs or domains in my logs been flagged by threat intelligence?` See [Security investigations](/docs/dojo-ai/mobot/example-prompts#security-investigations) for more examples.
* **Observability**. Spot error spikes, latency anomalies, and timeouts. For example, `Are there any error spikes happening in the last 15 minutes?` See [Observability investigations](/docs/dojo-ai/mobot/example-prompts#observability-investigations) for more examples.
* **Platform administration**. Check on Collectors, data sources, and data usage. For example, `Any collectors that have gone silent in the last few hours?` See [Platform administration](/docs/dojo-ai/mobot/example-prompts#platform-administration) for more examples.
* **Data volume and billing**. Ask about ingest volume by collector, source category, tier, or time range and get answers in any unit, without writing a query against the [Data Volume Index](/docs/manage/ingestion-volume/data-volume-index/) directly. Useful for admins tracking noisy sources and finance teams attributing spend. For example, `What are my top 10 source categories by daily ingest volume?` See [Data volume](/docs/dojo-ai/mobot/example-prompts#data-volume) for more examples.
* **How-to questions**. Get setup guidance and answers about the platform, sourced from official Sumo Logic documentation. For example, `How do I configure OpenTelemetry for my service?` See [Sumo Logic how-to questions](/docs/dojo-ai/mobot/example-prompts#sumo-logic-how-to-questions) for more examples.

## Key capabilities

* **Unified conversation**. Investigate logs and ask how-to questions without switching tools or losing context.
* **Choice of agents**. Use the Personal Assistant for everyday questions, or switch to a shared or custom agent, such as the SOC Analyst Agent or Root Cause Agent, for deep domain workflows. See [Choose an agent](#choose-an-agent).
* **Guided analysis**. Mobot asks targeted questions when your intent is ambiguous and identifies missing sources or partitions when required data is not configured.
* **Context-aware analysis**. Mobot plans multi-step analyses and considers relevant data sources, schemas, lookup tables, historical queries, and time ranges. It also uses queries from dashboards opened in your organization in the last 90 days through retrieval-augmented generation (RAG) to better understand your intent and data structure.
* **Documentation-grounded answers**. How-to responses include information and reference links from official Sumo Logic documentation.
* **Inline findings and visualizations**. Mobot returns structured results, highlights notable findings, recommends next steps, and generates charts that you can add to dashboards.
* **Content creation and management**. Create and manage monitors, dashboards, and playbooks through conversation, with a human in the loop before anything is deployed or activated. See [Create and manage content](#create-and-manage-content).
* **Cloud SIEM investigations**. On a Cloud SIEM insight, click **Ask Mobot** to continue a [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent) investigation in Mobot with the insight's evidence-backed verdict and context loaded. You start this from the insight, not from Mobot directly.
* **Personal memory**. The Personal Assistant can learn your preferences, habits, and frequently used workflows so its answers fit how you work. See [Personal memory](#personal-memory).
* **Conversation history**. Saved conversations let you resume, revisit, or branch previous investigations.
* **Mobot sidebar**. Open Mobot beside the page you are working on, with that page as context. See [Mobot Sidebar (Extended Preview)](/docs/dojo-ai/mobot/mobot-sidebar-preview).

## At a glance

- **Response time**. Typically under 2 seconds for most queries. See [response time FAQ](/docs/dojo-ai/mobot/faq#what-is-the-typical-mobot-response-time) for details.
- **Compatible log types**. Structured, semi-structured, and unstructured logs. Unstructured logs already used in dashboards do not require Field Extraction Rules. See [Compatible log formats](#compatible-log-formats) for details.
- **AI provider**. Amazon Bedrock (no customer data used for training). See [Security and compliance](#security-and-compliance) for details.

:::training Sumo Logic Academy

<SumoAcademy/>

* **Self-paced**. [Hands on with Mobot and DojoAI](https://learn.sumologic.com/hands-on-with-mobot-and-dojo-ai).
* **Instructor-led virtual classes**. [Workshops: Hands on with Mobot and DojoAI](https://www.sumologic.com/learn/training?_workshops=hands-on-mobot-dojo-ai#section-2).
:::

:::training Micro Lesson

Watch this micro lesson to learn what Mobot is, its key capabilities, and how its AI-powered, unified conversational interface accelerates your investigations.

<Iframe url="https://fast.wistia.net/embed/iframe/8jgl5h69np?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Introduction to Mobot"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

## Choose an agent

Inside Mobot, you can work with two types of AI agents:

* **Personal Assistant**. Your general-purpose co-pilot for navigating, administering, and querying data across Sumo Logic.
* **Shared agents and custom agents**. Specialized teammates for deep, autonomous operational workflows, such as alert triage and root cause investigation.

### Personal Assistant

Use the Personal Assistant for general platform guidance, feature discovery, configuration help, and quick ad hoc log analysis.

| What you want to do | Example prompts |
| --- | --- |
| Learn how features work | `What's the difference between a monitor and a scheduled search?` |
| Configure data collection | `Which collector should I use to bring in logs from AWS?` |
| Filter or transform ingest data | `How do I filter out noisy logs before they're ingested?` |
| Construct queries and analyze logs | `Write a query to parse status codes and count 5xx errors by service` or `Summarize errors from these log results` |
| Manage accounts and budgets | `How do I set an ingest budget for one team?` |
| Interpret what is on your screen | `Explain this query` or `What does this dashboard show?` |

:::tip
The Personal Assistant can write queries, explain operators, and run fast, exploratory log analysis. For deep domain workflows that need automated multi-step investigation, threat correlation, or service topology tracing, use the SOC Analyst Agent or Root Cause Agent instead.
:::

### Personal memory

:::info
Personal memory is in public preview.
:::

<!-- CONFIRM with PM: Confluence says "In Public Preview" in one heading and "In preview" elsewhere. If it is not public preview, use the Extended Preview badge pattern from mobot-sidebar-preview.md. -->

Personal memory lets the Personal Assistant learn from your preferences, habits, frequently used workflows, and past interactions, so its recommendations become more tailored to how you work.

To teach it, tell the Personal Assistant what to remember or how you want it to respond. For example:

* `Remember that I usually work on AWS ingestion issues and prefer concise setup steps.`
* `When I ask about dashboards, tailor your examples to executive usage views rather than engineering deep dives.`
* `Use my usual troubleshooting flow for noisy logs: check source category, parsing, and ingest filters first.`
* `Based on how I usually investigate failed deployments, suggest the next query I should run.`

:::note
The Personal Assistant can learn about your organization's environment, but that context is private to you. To teach an agent organization-wide or team-wide context that your teammates can use, use a shared agent such as the [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent) or [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent), or configure a shared custom agent in [Dojo Studio](/docs/dojo-ai/dojo-studio). In Dojo Studio you can add [knowledge](/docs/dojo-ai/dojo-studio#knowledge) and [memories](/docs/dojo-ai/dojo-studio#memories) for the whole agent.
:::

<!--
CONFIRM with PM before publishing. None of this is in the Confluence source:
1. How a user turns personal memory on or off, if they can.
2. How a user views, edits, or deletes what the Personal Assistant remembered.
3. Whether an admin can disable it for the org (Feature Management?).
4. Whether it works in the sidebar as well as the full-page view.
-->

### Shared and custom agents

Switch to a shared or custom agent when your investigation needs collaboration across team members, organizational context, or deep domain expertise.

* **SOC Analyst Agent**. Built for security operations. Correlates entities, triages Cloud SIEM Insights, investigates potential threats, and compiles incident summaries. See [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent).
* **Root Cause Agent**. Built for DevOps and SRE teams. Traces errors across distributed services, inspects metric anomalies, and diagnoses the blast radius of an outage. See [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent).
* **Custom agents**. Agents that you or your organization create in Dojo Studio. See [Configure Agents in Dojo Studio](/docs/dojo-ai/dojo-studio).

### Select and switch agents

Mobot keeps the agent you selected for the conversation. It does not switch agents for you partway through.

1. **Check the active agent**. The label next to the send button in the prompt bar shows which agent answers your next question.
1. **Switch agents**. Click **Switch agent**, then choose the Personal Assistant or any available shared or custom agent.
1. **Find more agents**. In the switch menu, select **All agents** to see the agents active in your organization, or open [Dojo Studio](/docs/dojo-ai/dojo-studio) to explore custom agents.

<!-- CONFIRM with PM: which agent is selected when Mobot first opens. -->

## Get started

1. **Open Mobot**. Click the **Mobot** tile on your **Home** tab or left nav.<br/><img src={useBaseUrl('img/dojo-ai/mobot/home-nav.png')} alt="Mobot tile on home page" width="650" />
   :::note
   If you have Cloud SIEM, you can also open Mobot from an Insight's **Details** page with the **Ask Mobot** button to continue an investigation with the insight's context already loaded. See [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/#investigate-the-insight-in-mobot).
   :::
1. Type a question in the text field and press Enter or click the send button.<br/><img src={useBaseUrl('img/dojo-ai/mobot/ask-something-mobotv2.png')} alt="Mobot interface showing unified prompt input" style={{border: '1px solid gray'}} width="600" />

With the Personal Assistant selected, you can ask something about your log data (for example, `Show me logs from last 15 minutes`) or a how-to question (for example, `How do I set up an OTel Collector?`). See [How Mobot responds](#how-mobot-responds) for what happens next, or jump to [Example end-to-end conversation](#example-end-to-end-conversation) to see it in action. To work with a different agent, see [Select and switch agents](#select-and-switch-agents).

## How Mobot responds

### Clarification prompts

If your question is ambiguous or does not match a specific source, Mobot asks a targeted follow-up question before running the analysis. The clarification message explains what additional information is needed and provides inline examples you can reference or type directly.

For example, asking `Show me logs from last 15 minutes` without specifying a source prompts Mobot to ask which application, service, or log source you are interested in, with inline examples such as `kubernetes`, `nginx`, or `auth_logs`.

<img src={useBaseUrl('img/dojo-ai/mobot/clarification-prompt-mobotv2.png')} alt="Mobot clarification prompt" style={{border: '1px solid gray'}} width="600" />

<img src={useBaseUrl('img/dojo-ai/mobot/clarification-prompt-logs-mobotv2.png')} alt="Mobot clarification prompt asking for a log source" style={{border: '1px solid gray'}} width="600" />

In this scenario, you'd respond with a source name, source category expression, or any keyword related to what you are looking for.

### Execution steps and inline results

After you respond, Mobot displays a **Thinking...** or **Planning...** indicator while it identifies relevant data sources and analyzes the problem. Results render as a structured table directly in the conversation, along with an option to open the query in Log Search.

<img src={useBaseUrl('img/dojo-ai/mobot/inline-results-mobotv2.png')} alt="Mobot inline results with thinking state" style={{border: '1px solid gray'}} width="700" />

### Notable findings

After returning results, Mobot summarizes anything that stands out at the bottom of the response, labeled **Notable**. For example, if two `WARN` entries share an unusual pattern, Mobot flags them, explains what they may indicate, and asks whether you want to investigate further.

<img src={useBaseUrl('img/dojo-ai/mobot/inline-results-summary-mobotv2.png')} alt="Mobot inline results table with key observations" style={{border: '1px solid gray'}} width="700" />

### Follow-up guidance

Mobot suggests follow-up questions to guide you through the next steps of your investigation. These suggestions appear in the interface and help you explore the data without needing to formulate queries from scratch. You can click a suggestion or type your own question to continue the conversation.

## Example end-to-end conversation

The following conversations show how you can investigate a problem through multiple conversational turns. For quick starting points grouped by task, see [Mobot Example Prompts](/docs/dojo-ai/mobot/example-prompts).

### Log analysis

**Prompt**: `I'm getting reports that users can't log in. Is auth-service having issues?`<br/><img src={useBaseUrl('img/dojo-ai/mobot/auth-service-issues-mobotv2.png')} alt="Mobot log analysis answer showing auth service error trend" style={{border: '1px solid gray'}} width="700" />

**Prompt**: `What does the error trend look like for my service over the past 24 hours?`<br/><img src={useBaseUrl('img/dojo-ai/mobot/org-service-errors-mobotv2.png')} alt="Mobot log analysis answer showing service error trend over 24 hours" style={{border: '1px solid gray'}} width="700" />

:::training Micro Lesson

Watch this micro lesson to learn how to use Mobot for log analysis — investigate issues, interpret findings, and identify recommended next steps.

<Iframe url="https://fast.wistia.net/embed/iframe/s4wzq3si28?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Using Mobot for Log Analysis"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

### Security investigation

You're a SecOps engineer using [Cloud SIEM](/docs/cse/) and receive an alert about suspicious network activity. Here's how to investigate using natural language.

#### Review network activity

**Prompt**: `Show me Cloud SIEM network records grouped by action`

Mobot returns network activity categorized by action type (Allowed, Blocked, Malicious, etc.). Notice `Malicious` appears in the results.

<img src={useBaseUrl('img/dojo-ai/mobot/cloud-siem-1-mobotv2.png')} alt="Mobot showing Cloud SIEM network records grouped by action type" style={{border: '1px solid gray'}} width="500" />

#### Focus on malicious events

**Prompt**: `Show me only the malicious activity`

Mobot filters to show just the malicious network events.

<img src={useBaseUrl('img/dojo-ai/mobot/cloud-siem-2-mobotv2.png')} alt="Mobot Cloud SIEM results filtered to show only malicious network activity" style={{border: '1px solid gray'}} width="800" />

:::tip
If your search doesn't return results, try using a wildcard (`Malicious*`). Searches are case-sensitive.
:::

#### Identify affected resources

**Prompt**: `Which URLs and users are involved?`

Mobot breaks down the malicious activity by target URLs and affected user accounts, helping you identify attack patterns and compromised credentials.

<img src={useBaseUrl('img/dojo-ai/mobot/cloud-siem-3-mobotv2.png')} alt="Mobot Cloud SIEM breakdown showing affected URLs and user accounts from malicious activity" style={{border: '1px solid gray'}} width="800" />

#### Next steps

In three conversational turns, you went from a general alert to:

* Reviewing all network activity types
* Isolating malicious events
* Identifying specific URLs targeted and users affected

Even if the activity was blocked, investigate the affected users in Cloud SIEM's endpoint records to check for lateral movement or other indicators of compromise.

### How-to answers

For how-to questions, Mobot returns a structured answer sourced from our official Sumo Logic documentation.

For example, asking `How do I set up an OTel Collector?` returns:

* A brief explanation of what the OTel Collector is and what it collects.
* Numbered installation steps with navigation paths for both the new UI and Classic UI.
* A table of supported platforms and installation methods.
* A key features summary.
* Reference links to the relevant documentation pages.

For more questions you can try, see [Sumo Logic how-to questions](/docs/dojo-ai/mobot/example-prompts#sumo-logic-how-to-questions).

## Working with log results

### Query syntax

If you'd rather work with explicit query syntax, Mobot recognizes these patterns too:

* `Count logs by [fields]` and `Group logs by [fields]` produce the same result.
* `Sort by [fields] [in descending order]`.
* `Percentage by [field] values`.
* `Find [statistic] for [field] (max, min, standard deviation, and so on)`.
* `Apply logreduce to logs`.
* `Filter by [field] contains [keyword]`.

### Time range

By default, searches run with a 15-minute time range. If a search does not return results, expand the time range.

Click the clock icon and select your desired time range from the drop-down, then click the blue search button.

<img src={useBaseUrl('img/dojo-ai/mobot/time-period.png')} alt="Mobot time range selector dropdown with clock icon and search button" style={{border: '1px solid gray'}} width="600" />

Mobot understands relative time expressions. Use `last X` or `past X` with time units for rolling time windows:

* `within the last 60 minutes`
* `in the last 6 months`
* `over the last 7 days`
* `in the last 24 hours`
* `last 48 hours`, `last 90 days`, `last 12 months`
* `last week`, `last month`, `last night` (as rolling ranges)

### Chart type

Mobot automatically visualizes data results, or you can change it to a different [chart type](/docs/dashboards/panels), such as **Table**, **Bar**, **Column**, **Line**, **Area**, **Pie**, **Scatter**, **Map**, or **Bubble**. In this example, we convert the table data to a map visualization.

<img src={useBaseUrl('img/dojo-ai/mobot/geo-chart-mobotv2.png')} alt="Mobot displaying log data as a geographic map visualization with regional data points" style={{border: '1px solid gray'}} width="800" />

Mobot uses the following rules to deduce chart type automatically:
* If both latitude and longitude fields exist, it returns a **Map** chart.
* If there is only one field and one record, it returns a single value panel.
* If a `sort` operator is present and there are string fields, it returns a **Table**.
* If there is a `_timeslice` field, it returns a **Line** chart if there are numeric fields, or a **Table** if there are string fields.
* If there is one string field, one numeric field, and the record count is less than 6, it returns a **Pie** chart.
* If there is one string field, less than 3 numeric fields, and the record count is less than 20, it returns a **Line** chart.
* If none of the above conditions are met, it defaults to a **Table**.

Click **Add to Dashboard** to export an AI-generated dashboard for root cause analysis.

<img src={useBaseUrl('img/dojo-ai/mobot/add-to-dashboard.png')} alt="Mobot 'Add to Dashboard' button for exporting visualizations to dashboards" style={{border: '1px solid gray'}} width="500" />

### Edit query code

You can manually change the log search query generated by Mobot by clicking in the code editor field, editing your query, then clicking the blue search button (magnifying glass).

<img src={useBaseUrl('img/dojo-ai/mobot/code-editor-mobotv2.png')} alt="Mobot code editor showing generated query with save button (magnifying glass icon)" style={{border: '1px solid gray'}} width="500" /><br/>

:::tip
New to Sumo Logic query language? [Learn more](/docs/search/search-query-language).
:::

### Open in Log Search

Open your query in [Log Search](/docs/search) to access full search functionality, take action, or save the search for later. There are two ways to do this:

From your conversation, click a results bubble.<br/><img src={useBaseUrl('img/dojo-ai/mobot/open-in-log-search-view-results-mobotv2.png')} alt="Mobot conversation bubble showing clickable results to open in Log Search" style={{border: '1px solid gray'}} width="600" />

Or, from the query section, click **Open in Log Search**.<br/><img src={useBaseUrl('img/dojo-ai/mobot/open-in-log-search.png')} alt="Open in Log Search icon button in Mobot query section" style={{border: '1px solid gray'}} width="600" />

### Audit Mobot queries

:::info Required permissions
You need to be an account administrator.
:::

:::info Prerequisites
The [search audit index](/docs/manage/security/audit-indexes/search-audit-index) needs to be enabled for your organization.
:::

Administrators can audit Mobot's actions using the [Audit Event Index](/docs/manage/security/audit-indexes/audit-event-index/), and the queries it generates using the [Search Audit Index](/docs/manage/security/audit-indexes/search-audit-index/).

To audit Mobot's actions and user prompts:
1. Open **Log Search**.
1. Use the following query:
   ```sumo
   _index=sumologic_audit_events
   | where invocationdetails.agentname in ("mobot")
   ```
1. Set your [time range](#time-range) to cover the period when prompts were executed (for example, last 24 hours).

To view queries run by Mobot:
1. Open **Log Search**.
1. Use the following query for Mobot Log Search:
   ```sumo
   _index="sumologic_search_usage_per_query"
   | where query_type contains "Mobot"
   | count user_name, query
   ```
1. Use the following query for Mobot SOC Analyst Agent:
   ```sumo
   _index="sumologic_search_usage_per_query"
   | where query_type contains "Agent"
   | count user_name, query
   ```
1. Set your [time range](#time-range) to cover the period when queries were run (for example, last 24 hours).

## Create and manage content

Beyond analyzing logs, Mobot can create, edit, and summarize Sumo Logic content through natural language. Describe what you want and review Mobot's draft before you act on it. Mobot keeps a human in the loop: it does not deploy a monitor or activate a playbook without your explicit approval, and your existing [role-based access control](/docs/manage/users-roles/) permissions apply to everything it does.

### Conversational Monitors

Create and update log-based [monitors](/docs/alerts/monitors) from plain-language prompts, instead of writing queries and configuring thresholds by hand. Mobot supports static, anomaly, and outlier detection for logs monitors only — not metrics or SLO monitors — and keeps a human in the loop: no monitor goes live until you confirm it.

For the full walkthrough, including example prompts, known limitations, and FAQ, see [Create a Monitor with Mobot](/docs/alerts/monitors/create-monitor-with-mobot).

### Conversational Dashboards

Create dashboard panels through conversation instead of writing queries and configuring panels by hand. Describe what you want to see (for example, `Create a line chart showing API latency spikes for the checkout service over the last 3 hours`), and Mobot writes the query, selects the panel type, and builds the panel. For the full walkthrough, including supported visualization types and current limitations, see [Create Dashboard Panels with Mobot](/docs/dashboards/create-panel-with-mobot).

<!-- Uncomment once Mobot can also read a dashboard you have open (https://github.com/SumoLogic/sumologic-documentation/pull/6937)
Mobot also helps you read a dashboard you already have open:

- **Summarization**. Get a plain-language narrative of overall system health and the key takeaways across panels.
- **Anomaly detection**. See deviations from baseline, unusual spikes, and unexpected drops flagged automatically.
- **Time-range comparison**. Compare performance across periods (for example, today versus yesterday), with percentage changes and top contributors.
- **Drilldown questions**. Ask questions about the open dashboard (for example, `Why did error rates spike at 2 PM?`) and get context-aware answers anchored to the underlying data.

Known limitations:

- Summaries evaluate the top 10 rows or data series per panel, ranked by variance or anomaly score. Lower-impact data is excluded from the narrative.
- Analysis is scoped to the dashboard you have open. Mobot cannot correlate data across separate dashboards.
- Follow-up context is kept only within the current session.
-->

### Conversational Playbooks

Create and edit Automation Service [playbooks](/docs/platform-services/automation-service/playbooks) through natural language, using the Mobot chat box built into the Playbooks editor, instead of building node by node on the visual canvas. Describe the automation you want, and Mobot proposes a plan, asks clarifying questions, and builds the playbook for you. The visual canvas is unchanged and remains fully available for manual edits.

For the full walkthrough, see [Create Playbooks with Mobot](/docs/platform-services/automation-service/playbooks/create-playbooks-with-mobot).

<ConvPlaybookLimits/>

## Managing conversations

### My conversations

Your past conversations live in the **My Conversations** panel. There is no button labeled **My Conversations**. To open (or hide) the panel, click the panel icon to the left of the conversation title at the top of Mobot.

To resume a conversation, open the **My Conversations** panel and click the one you want. Conversations you start from an MCP client appear here too. See [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server).

Mobot automatically titles conversations based on your first question. You can rename a conversation by hovering over it in the panel and clicking the pencil icon.

Conversation history is useful when working on multiple incidents at the same time. Revisit earlier turns to compare or branch analyses without repeating prior steps.

### New conversation

To start a fresh session, click **New Conversation** in the top right. This clears the current session and starts with a clean slate.

<img src={useBaseUrl('img/dojo-ai/mobot/new-conversation.png')} alt="New Conversation button in top right of Mobot interface" style={{border: '1px solid gray'}} width="300" />

Start a new conversation when you:

- Switch to a completely different topic or use case.
- Find the current thread has gone in the wrong direction or is based on incorrect assumptions.
- Want to reset context so prior constraints do not influence new results.

Continue the same conversation when you:

- Refine or dig deeper into the same question.
- Want Mobot to build on prior results or context.
- Explore a problem through multiple follow-up questions.

If you find yourself re-explaining the problem or correcting earlier assumptions, it's usually better to start fresh.

### Share conversation

You can share a specific conversation with other users, which can be useful for reporting issues or sharing examples with your team.

1. Click the **Share** icon.<br/><img src={useBaseUrl('img/dojo-ai/mobot/share-conversation.png')} alt="Share Conversation button in top right of Mobot interface" style={{border: '1px solid gray'}} width="300" />
1. In the **Share Conversation** dialog:<br/><img src={useBaseUrl('img/dojo-ai/mobot/share-conversation-dialog.png')} alt="Share Conversation dialog" style={{border: '1px solid gray'}} width="800" />
   * **Share with specific users and roles**. Enter names, roles, or your entire organization in **Add people or roles...** to grant them access to the conversation.
   * **See who has access**. Expand to view a list of everyone who currently has access to the conversation.
   * **Get sharable URL**. Copy a URL that opens the conversation for anyone with access.
1. Click **Done**.

## Tips for better results

### Start with a clear question

* **Describe the outcome**. Start with a business question instead of query syntax. For example, ask `Are API errors increasing?` instead of starting with operators and fields.
* **Include relevant context**. Specify a service, source, time range, unit, or field name when you know it. `Show me 500 errors from the API service, grouped by status code` provides more context than `Show me errors`.
* **Start broad when exploring unfamiliar data**. Ask `Show me the most recent logs` to learn which fields are available, then refine the result.
* **Ask complete how-to questions**. Instead of typing `Collectors`, ask `How do I install a Collector on Windows?`

### Refine the conversation

* **Layer refinements**. Start with `Show me API errors`, then follow up with `Group by status code` and `Show the last 6 hours` instead of rewriting the entire question.
* **Correct unexpected results**. Tell Mobot what to change. For example, ask `Do not filter by namespace. Group by error type instead` or `Use P90 instead of P50`.
* **Clarify field names**. If similar names cause confusion, specify the field explicitly, such as `<field_name>`.
* **Change units**. Ask Mobot to `Convert GB to bytes` or `Show in milliseconds`.

### Improve log results

* **Reference dashboards**. Try using the name or description of a dashboard panel that uses the relevant data source.
* **Change the chart type**. When results appear in a table, switch to a time-series chart to see trends more clearly.
* **Modify an existing query**. Ask Mobot to add or remove fields or to add `where`, `sort`, or `avg()` clauses.
* **Fix a broken query**. Paste a query with invalid syntax and ask Mobot to correct it.

### Improve how-to answers

* **Provide troubleshooting details**. For example, ask `I'm getting a 403 error when setting up an AWS integration. What could be wrong?`
* **Reference specific features**. Use product names when you know them. `How do I use Field Extraction Rules?` provides more context than `How do I extract fields?`
* **Follow up naturally**. If the initial answer is close, refine it with a question such as `What about Azure instead of AWS?`

## Additional considerations

### Compatible log formats

Mobot works with JSON logs, partial JSON logs, and unstructured logs. It cannot query metrics or trace telemetry.

Mobot applies parsing logic to unstructured logs (raw, text-based log data that doesn't follow a structured format like JSON) without requiring Field Extraction Rules (FERs). It prioritizes unstructured logs that are already used in dashboards, so it may not interpret every raw log source right away—support continues to expand beyond dashboards over time.

* **Broader coverage**. Mobot parses and generates insights from unstructured log formats, even without FERs, making it useful for environments with custom or inconsistent log types.
* **Performance and reliability**. Response times and suggestion accuracy are consistent with Mobot's structured log experience.
* **Security and compliance**. The same strict data handling and privacy standards apply.

:::tip
If a log file contains a mix of JSON and non-JSON formatting, isolate the JSON portion by adding a left curly brace (`{`) to the source expression: `(_sourceCategory=monitor-manager "{") | count by %"customerid"`
:::

### Role-based access control

Role-based access control (RBAC) is not supported for contextual suggestions and autocompletions. A user blocked by [log search RBAC](/docs/manage/users-roles/roles/construct-search-filter-for-role/) may see suggestions for unpermitted source expressions, but those searches will not execute.

### Search behavior and data tier access

Mobot follows the same search behavior as standard log search and respects your account's data configuration.

* **Flex pricing**. If you are on [Flex pricing](/docs/manage/partitions/flex), all data is stored in a single intelligent layer and pricing is based on the volume of data scanned.
* **Tiered pricing**. If you are on a [tiered pricing](/docs/manage/partitions/data-tiers/searching-data-tiers/) plan, Mobot searches across continuous data tiers only, unless you specify otherwise. To query a specific tier, include the `_dataTier` field in your prompt. For example:
   ```sumo
   _dataTier=Infrequent
   ```

### Known limitations

Mobot continues to evolve. Current limitations include:

**Use cases**
* Log analysis only. Metrics, traces, and other telemetry types are not supported.
* Capabilities are constrained by available skills. Domain intelligence and planning capabilities are still evolving.

**Access and actions**
* Read-only for your data. Mobot can query and analyze data but cannot modify, delete, or ingest it. It can create monitors, dashboards, and playbooks through conversation. See [Create and manage content](#create-and-manage-content).
* Content creation is limited to log-based monitors, dashboards, and playbooks. Mobot cannot create scheduled searches, and it cannot create metric- or SLO-based monitors.
* No access to external systems (for example, CRM, databases, APIs, PagerDuty, Jira, or Splunk).

**Data and query constraints**
* Only works with data that has been ingested and is still within your retention window.
* Large time ranges (30 or more days) may be slow or time out.
* Very complex or deeply nested queries may hit platform limits.

**Experience**
* Performance and latency vary depending on query complexity.
* Responses may not always be fully accurate or complete.
* Ambiguous questions may require clarification (for example, "search performance" could have multiple meanings).
* No memory across sessions. Each conversation starts fresh.

**Guardrails**
* Responses are based only on available log data.
* Legal, safety, and content guardrails are in progress and will continue to be strengthened.

## Security and compliance

Mobot leverages foundational models provided by Amazon Bedrock, inheriting their compliance and security posture. For detailed information, refer to:

* [Security in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/security.html)
* [Amazon Bedrock Security and Privacy](https://aws.amazon.com/bedrock/faqs/#security--ny85yy)

All aspects of the Sumo Logic service, including Mobot, adhere to the security and compliance requirements outlined in our [service agreement](https://www.sumologic.com/service-agreement) or in individually negotiated contracts.

* **Customer data privacy**. No customer data or PII is used to train the AI models. Context for AI processing is limited to schema and field samples, reviewed for legal and compliance purposes.
* **Rolling data expiration**. Some features may store conversation history temporarily for performance, but data is expired on a rolling basis.
* **AI provider**. Mobot uses a foundation model served by Amazon Bedrock. The provider has no access to your data.

## FAQ

For answers to common questions, see the [Mobot FAQ](/docs/dojo-ai/mobot/faq).

## Feedback

Let us know what you think by clicking the thumbs up icon to confirm a useful result, or the thumbs down icon to tell us how to improve.

<img src={useBaseUrl('img/dojo-ai/mobot/feedback-thumbs.png')} alt="Thumbs up and thumbs down feedback buttons in Mobot interface" style={{border: '1px solid gray'}} width="400" />

## Opting out

### Feature Management

An administrator can turn Mobot off for your entire organization from the **Feature Management** page (**Administration** > **Account** > **Feature Management**). This page is available to all paid customers (not free or trial accounts) to any user with the Administrator role or the **Manage Organization Settings** permission.

Mobot is part of the single **AI features** toggle, along with Parse Assist, Dojo Studio, and all agents. Turning it off disables all of them together, and Mobot requests return a message that AI features are turned off for your organization. Turning it back on restores your previous settings. To turn off only an agent, such as the SOC Analyst Agent, use its **Enabled** setting in [Dojo Studio](/docs/dojo-ai/dojo-studio). See [Feature Management](/docs/dojo-ai/about/#feature-management) for details.

Parent and child orgs have AI features enabled by default. The parent org setting takes priority. If a parent org administrator turns **AI features** off for a child org, a child org administrator cannot turn it back on, and the toggle is greyed out on the child org's **Feature Management** page. If the parent org leaves it on, a child org administrator can turn it on or off for their own org.

<MSSPfeatureMgmt/>

<img src={useBaseUrl('img/dojo-ai/feature-management.png')} alt="Feature Management page showing the AI features, MCP Server access, Dojo AI role-based access, and Data Masking toggles" style={{border: '1px solid gray'}} width="800" />

You can toggle features for child orgs from **Organizations** > **Manage Accounts** > **More Actions** > **Manage Features**; see [Manage features](/docs/manage/manage-subscription/create-and-manage-orgs/manage-orgs-for-mssps/#manage-features).

If you previously opted out of Mobot, you'll need to opt back in from this page to regain access at GA, or contact your account team. Trial accounts do not have Mobot enabled by default.

For help, contact our [Support team](https://support.sumologic.com/support/s/).

## Additional resources

* [AI Capabilities](/docs/dojo-ai)
* [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server). Run Mobot investigations from Claude Code, GitHub Copilot, and other MCP clients.
* **Self-paced**. [Hands on with Mobot and DojoAI](https://learn.sumologic.com/hands-on-with-mobot-and-dojo-ai).
* [Mobot Instructor-Led Virtual Workshops](https://www.sumologic.com/learn/training?_workshops=hands-on-mobot-dojo-ai#section-2).
* [DojoAI Overview](https://www.sumologic.com/solutions/dojo-ai). Learn about DojoAI, the multi-agent platform Mobot is part of, alongside the SOC Analyst Agent and other specialized agents.

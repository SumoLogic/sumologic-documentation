---
id: about
title: About DojoAI
sidebar_label: Overview ✨
description: Learn what DojoAI includes, where to find each capability, and how to manage DojoAI Credits, Feature Management, and access to AI features in Sumo Logic.
keywords:
  - ai
  - dojoai
  - mobot
  - soc analyst agent
  - mcp server
  - agentic ai
  - llm
  - root cause agent
  - log analysis agent
  - platform optimization agent
  - dojoai credits
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import MSSPfeatureMgmt from '../reuse/mssp-feat-mgmt.md';

[DojoAI](https://www.sumologic.com/solutions/dojo-ai) helps you investigate faster, build content in plain language, and connect your own AI tools to your Sumo Logic data. This page explains what DojoAI includes, where to find each part in the product, and how administrators configure it.

## What is DojoAI?

DojoAI is Sumo Logic's multi-agent AI platform for security and cloud operations. Agents work together to detect threats, investigate incidents, explore data, and answer platform questions, with a human in the loop at every step. DojoAI is built and deployed on AWS and is available through Sumo Logic and in AWS Marketplace. It is made up of:

**Agents**. Teammates that work with your team on demand or autonomously in the background:

* **DojoAI agents**. The [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent) investigates Cloud SIEM insights, the [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent) investigates monitor alerts, the [Log Analysis Agent](/docs/dojo-ai/agents/log-analysis-agent) guides log analysis and recommends monitors, and the [Platform Optimization Agent](/docs/dojo-ai/agents/platform-optimization-agent) answers how-to questions and finds ingest savings.
* **Custom agents**. Create your own agents in [Dojo Studio](/docs/dojo-ai/dojo-studio), configured with your team's knowledge, instructions, and connections. Custom agents are in public preview.

**Interaction**. Ways to work with DojoAI agents and capabilities:

* **Mobot assistant**. The chat interface. Ask questions and take action in plain language, and Mobot connects you to the right agent.
* **In the product**. Use the **Dojo AI** page (**Studio** and **Recommendations**) and the **AI Investigation** tabs on Cloud SIEM insights and monitor alerts to manage agents, see what they are doing, and act on their findings.
* **External access**. The [MCP server](/docs/dojo-ai/mcp-server) connects external AI clients, such as Claude Code, to your Sumo Logic data.

A human stays in the loop at every step, and you can turn DojoAI capabilities on or off in [Feature Management](/docs/dojo-ai/about/#feature-management).

**Dojo AI** is also the name of a page in the left navigation. Its **Studio** tab is where you configure agents, such as their instructions, knowledge, and tasks, and its **Recommendations** tab (Preview) lists proactive recommendations. It is one part of the platform, not the whole thing.

{/* PLACEHOLDER: Add the Dojo AI **Home** tab here when it is live to customers. */}

:::tip
Look for the sparkle icon (✨) in the docs table of contents to find AI features.
:::

## Where to find things

Sumo Logic's AI capabilities show up in several places in the product. Use this table to find the right doc.

| I want to... | Go to | Docs |
|:--|:--|:--|
| Chat with an agent, ask questions about my data, or create content in plain language | **Mobot** | [Mobot](/docs/dojo-ai/mobot) |
| Create a monitor, dashboard panel, playbook, or Cloud SIEM rule from a prompt | The monitor, dashboard, playbook, or rule page, which opens Mobot | [Create a monitor with Mobot](/docs/alerts/monitors/create-monitor-with-mobot), [Create a panel with Mobot](/docs/dashboards/create-panel-with-mobot), [Create playbooks with Mobot](/docs/platform-services/automation-service/playbooks/create-playbooks-with-mobot), [Create rules with Mobot](/docs/cse/rules/create-rules-with-mobot) |
| Review an agent's verdict on a Cloud SIEM insight, and continue the investigation in Mobot | The insight's **AI Investigation** tab | [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent) |
| Review a root cause investigation for a monitor alert | The alert's **AI Investigation** tab | [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent) |
| Teach an agent my team's facts, patterns, and practices | **Dojo AI** > **Studio** | [Knowledge in Dojo Studio](/docs/dojo-ai/configure-agents/knowledge) |
| See how much time Mobot and the agents save my team | **Administration** > **Account Overview** > **Value Overview** tab | [Value Overview](/docs/manage/manage-subscription/value-overview) |
| Turn AI features on or off, or audit AI activity | **Administration** > **Account** > **Feature Management** | [Feature Management](/docs/dojo-ai/about/#feature-management) |
| Connect Claude Code, GitHub Copilot, or another AI client to my data | Your AI client | [MCP server](/docs/dojo-ai/mcp-server) |
| Understand how AI features handle my data | | [AI Trust and Data FAQ](/docs/dojo-ai/trust-data-faq) |

## Agents

DojoAI agents are teammates that work with your team on demand or in the background, with humans in control.

### SOC Analyst Agent

Investigate Cloud SIEM insights faster with the [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent), which applies agentic reasoning to analyze alerts and deliver evidence-backed verdicts (malicious, suspicious, or benign). It correlates related activity, maps entity relationships, and summarizes findings, so analysts start with an investigation instead of a raw alert. From there, you can continue digging in Mobot using natural language to explore scope, impact, and supporting evidence, then generate a structured incident report to document your findings.

:::note
The SOC Analyst Agent requires a Cloud SIEM subscription and is opt-in. See [Availability](/docs/dojo-ai/agents/soc-analyst-agent/#availability).
:::

### Root Cause Agent

The [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent) investigates observability alerts. It gathers telemetry, follows signals across logs and metrics, and returns a verdict, findings, supporting evidence, and recommended actions. Each finding links to the log search or metrics query that produced it, so you can verify the result yourself. You can continue the investigation in Mobot.

### Log Analysis Agent

<p><a href={useBaseUrl('docs/preview')}><span className="preview-private">Private Preview</span></a></p>

[Log Analysis Agent](/docs/dojo-ai/agents/log-analysis-agent) analyzes logs and helps teams identify gaps in log monitoring so they can detect recurring issues sooner. It recommends monitors that you can review, customize, and create to improve reliability. Currently in Private Preview. To participate, contact your Sumo Logic account representative.

### Platform Optimization Agent

<p><a href={useBaseUrl('docs/preview')}><span className="preview-extended">Extended Preview</span></a></p>

[Platform Optimization Agent](/docs/dojo-ai/agents/platform-optimization-agent) helps you optimize queries, tune dashboards and find data blind spots to get more from the Sumo Logic platform.

{/* PLACEHOLDER: DojoAI Recommendations is in Extended Preview and its page is hidden. Uncomment when released.

## DojoAI Recommendations

[DojoAI Recommendations](/docs/dojo-ai/dojoai-recommendations-preview) proactively monitors your environment and flags issues such as slow queries, bloated dashboards, and missing data sources. Each recommendation appears on the **Recommendations** page with a plain-language explanation and a fix you can preview before applying. Extended Preview. To participate, contact your Sumo Logic account representative.
*/}

## Mobot

[Mobot](/docs/dojo-ai/mobot) is the conversational interface for DojoAI. Ask questions in plain language to analyze log data, investigate incidents, or get answers sourced from official documentation, without writing queries. Mobot connects you to the agents described above.

Beyond analysis and platform guidance, Mobot also lets you create, edit, and summarize content through natural language such as monitors, dashboards, and playbooks.

See also: [Mobot Example Prompts](/docs/dojo-ai/mobot/example-prompts).

## Sumo Logic MCP server

The [Sumo Logic MCP server](/docs/dojo-ai/mcp-server) connects MCP-compatible AI clients, such as Claude Code and GitHub Copilot, to your Sumo Logic data, with no custom integrations required. Use natural language to run log searches, triage Cloud SIEM insights and detection rules, retrieve alerts, and manage dashboards, with the same governance and access controls you already rely on. Any paid customer can activate the MCP server through a self-service feature in admin settings. You can also run Mobot investigations from your MCP client. See [Mobot in the MCP Server](/docs/dojo-ai/mcp-server/mobot-in-mcp-server).

## Configure DojoAI

Administrators configure DojoAI in two places: [Dojo Studio](#dojo-studio) for each agent's settings, and [Feature Management](#feature-management) for which DojoAI features are turned on. [DojoAI Credits](#dojoai-credits) covers how usage is metered.

### Dojo Studio

[Dojo Studio](/docs/dojo-ai/dojo-studio) (**Dojo AI** > **Studio**) is where you create, configure, and manage DojoAI agents. Each agent has its own settings, grouped as follows:

* **General**. The agent's name, description, and status.
* **Instructions**. Guidance that tells the agent how to work.
* **Knowledge**. The facts, patterns, and practices your team relies on, such as your environment, runbooks, and past incidents. See [Knowledge](/docs/dojo-ai/configure-agents/knowledge).
* **Memories**. Context the agent keeps from earlier work.
* **Skills**. Reusable capabilities the agent can apply.
* **Permissions** and **Sharing**. Who can view, use, and manage the agent.
* **Integrations**. The third-party tools and actions the agent can use.
* **Tasks**. The work the agent runs, and what triggers it.
* **Volume & Overage**. Usage limits for the SOC Analyst Agent.

You can also create your own custom agents, which are in public preview.

### Feature Management

**Feature Management** (**Administration** > **Account** > **Feature Management**) is where administrators turn features, including AI features and data masking, on or off for your organization. It's available to any user with the Administrator role or the **Manage Organization Settings** permission.

<img src={useBaseUrl('img/dojo-ai/feature-management.png')} alt="Feature Management page showing the AI features, MCP Server access, Dojo AI role-based access, and Data Masking toggles" style={{border: '1px solid gray'}} width="800" />

The page lists each feature with its status, when it was last modified, who modified it, and an **Enabled** toggle. It has these features:

* **AI features**. The single master toggle for DojoAI. It covers Dojo Studio, the Root Cause Agent, the SOC Analyst Agent, Mobot, and Parse Assist. The SOC Analyst Agent no longer has a separate toggle.
* **MCP Server access**. Controls whether MCP clients can connect to the [Sumo Logic MCP server](/docs/dojo-ai/mcp-server). It is a separate setting.
* **Dojo AI role-based access**. A sub-toggle that applies only while **AI features** is on. See [Control access to DojoAI](#control-access-to-dojoai).
* **Data Masking**. Controls whether you can create and use [data masking rules](/docs/manage/data-masking) to hide sensitive values in log search results.

If your org is not a parent org, you manage all of these features from this page. The **Organizations** tab and the **App Catalog** toggle are for parent orgs only.

<MSSPfeatureMgmt/>

#### Turn AI features on or off

AI features are on by default. To turn them off for your organization, go to **Administration** > **Account** > **Feature Management** and turn off the **AI features** toggle. Turning a feature off does not delete data. It only prevents new usage.

When **AI features** is off, no DojoAI capability is available to your organization. This includes Dojo Studio, all agents, Mobot, and Parse Assist. Requests from the product, Slack, MCP clients, and the API are rejected, and blocked requests return a message that AI features are turned off for the organization.

Turning **AI features** off does not delete any settings, data, or history. When you turn it back on, Sumo Logic restores your saved **Dojo AI role-based access** setting and each agent's enabled or disabled state.

Turning **AI features** off also exempts your organization from future AI feature rollouts.

To opt out of specific AI features instead, contact your Sumo Logic account team or open a support ticket.

You can read and set **AI features** and **Dojo AI role-based access** through the API and Terraform, including for child organizations.

#### Turn an agent on or off

With **AI features** on, you turn each agent on or off individually in [Dojo Studio](/docs/dojo-ai/dojo-studio). This applies to the SOC Analyst Agent, the Root Cause Agent, and custom agents. The agent's **Enabled** setting is in its [General settings](/docs/dojo-ai/dojo-studio#general-settings). To turn off every agent at once, turn off **AI features**.

#### Changes to existing settings

Existing organizations keep the same effective behavior. Sumo Logic combined the old **AI features** and **SOC Analyst Agent** toggles as follows:

| Before | After |
|:--|:--|
| **AI features** on, **SOC Analyst Agent** on | **AI features** on, SOC Analyst Agent enabled in Dojo Studio |
| **AI features** on, **SOC Analyst Agent** off | **AI features** on, SOC Analyst Agent disabled in Dojo Studio |
| **AI features** off, **SOC Analyst Agent** on | **AI features** on, SOC Analyst Agent enabled in Dojo Studio |
| **AI features** off, **SOC Analyst Agent** off | **AI features** off |

If either toggle was on, **AI features** is on. If you had turned off the **SOC Analyst Agent**, it stays off in Dojo Studio.

#### Control access to DojoAI

DojoAI is enabled at the organization level. You cannot turn it on or off for individual users. All AI interactions enforce user-level permissions, so no one can access data or run platform actions they aren't authorized to perform manually.

To limit who can use DojoAI by role, turn on **Dojo AI role-based access**. Roles then need the **View Dojo AI** capability to use DojoAI and the **Administer Dojo AI** capability to create a custom agent. The Administrator role always keeps every DojoAI capability. When the setting is off, every user can use DojoAI and create agents. See [Dojo Studio](/docs/dojo-ai/configure-agents/custom-agents).

#### Audit DojoAI usage

Administrators can audit all DojoAI activity with the [Audit Event Index](/docs/manage/security/audit-indexes/audit-event-index/). Run a targeted audit query to see both user activity and the actions agents perform in your environment.

```sumo
_index=sumologic_audit_events
| where invocationdetails.agentname in ("mobot", "soc_analyst_agent")
```

The audit includes:

* **User activity**. Individual user prompts, queries, and shared Mobot conversation threads.
* **Actions on customer data**. Log searches, playbook executions, and triage steps performed by agents across the platform.

Log searches that Mobot runs on your behalf are also tracked in the [Search Audit Index](/docs/manage/security/audit-indexes/search-audit-index/). See [Audit Mobot queries](/docs/dojo-ai/mobot/about#audit-mobot-queries).

### DojoAI Credits

DojoAI Credits is a shared, organization-wide monthly credit pool for DojoAI usage. It replaces per-user daily prompt limits. Mobot prompts, SOC Analyst Agent investigated insights, and Root Cause Agent investigations draw from the pool.

* **Alerts**. You're notified when usage reaches 80%, 90%, and 100% of the pool. To set your own thresholds, see [Monitor DojoAI credit usage](#monitor-dojoai-credit-usage).
* **Overage**. Agents keep running if you exceed the monthly allocation.
* **Daily free prompts**. You can keep the daily free Mobot prompts instead of using a credit pool.

To size a credit pool, contact your Sumo Logic account team. To monitor usage by agent, see [DojoAI credits](/docs/manage/manage-subscription/sumo-logic-credits-accounts/#dojoai-credits) in **Account Overview** (single-organization Credits accounts only).

### Monitor DojoAI credit usage

Besides the built-in notifications, DojoAI does not include an alert with thresholds you choose. To get notified at your own thresholds, create a [monitor](/docs/alerts/monitors/create-monitor/) or a [scheduled search](/docs/alerts/scheduled-searches/schedule-search/) on the DojoAI credit usage events in the [System Event Index](/docs/manage/security/audit-indexes/system-event-index/). To view usage by agent instead, see [DojoAI credits](/docs/manage/manage-subscription/sumo-logic-credits-accounts/#dojoai-credits) in **Account Overview**.

#### DojoAI credit usage events

Sumo Logic records DojoAI credit usage as `AICreditUsageInfo` events. Each event includes the following fields:

* `orgid`. Your organization ID.
* `totalcredits`. The total credits in the current DojoAI credit cycle.
* `creditsused`. The credits used so far in the current credit cycle.
* `creditsremaining`. The credits left in the current credit cycle.
* `percentageused`. The percentage of credits used in the current credit cycle.

:::note
- `percentageused` resets to 0 at the start of each DojoAI credit cycle, which is 30 days by default.
- `AICreditUsageInfo` is a separate event from `CreditUsageInfo`, which tracks Platform credit usage. Existing credit usage monitors do not trigger on DojoAI usage, and you do not need to change them.
:::

#### Sample query

Use the following query to return the highest `percentageused` value for each organization, along with its credit totals:

```sql
_index="sumologic_system_events"
| where (eventname = "AICreditUsageInfo")
| max(percentageused) as percentageused by orgid,totalcredits,creditsused,creditsremaining
```

The query filters the System Event Index for `AICreditUsageInfo` events and groups the results by `orgid`, `totalcredits`, `creditsused`, and `creditsremaining`. Use the `percentageused` column as the trigger condition for a monitor or scheduled search.

#### Set up an alert

Choose the option that fits how you want to be notified.

* **Monitor**. Use a monitor to send a Warning or Critical alert to channels such as email, Slack, or a webhook. Create a [monitor](/docs/alerts/monitors/create-monitor/) with the sample query, and set the trigger condition on `percentageused`. For example, send a Warning at 80 and a Critical at 90.
* **Scheduled search**. Use a scheduled search to run the query on a schedule and send the results to an email address or a webhook. [Schedule the search](/docs/alerts/scheduled-searches/schedule-search/) and set the alert condition on `percentageused`.

Change the following values to fit your needs:

* **Threshold**. The `percentageused` value that triggers the alert.
* **Time range and frequency**. How far back the search looks and how often it runs. `percentageused` is cumulative within a credit cycle, so a short time range is enough for a monitor, which supports up to 24 hours. For a scheduled search, use a time range that covers your credit cycle.
* **Notification channel**. Where Sumo Logic sends the alert.

## Common AI terms

* **Agent**. Software that perceives its environment, makes decisions, and takes actions toward a goal. Examples in Sumo Logic include the SOC Analyst Agent and the Root Cause Agent.
* **Agentic AI** takes generative AI further by enabling autonomous, multi-step reasoning and action. Agentic systems can plan, use tools, and coordinate specialized agents to complete complex tasks like triaging a security incident or translating a natural-language question into a log query, with a human in the loop.
* **Artificial intelligence (AI)** encompasses machines that mimic human-like intelligence, leveraging algorithms to compute tasks efficiently. It includes machine learning, deep learning, generative AI, and agentic AI.
* **Deep learning**, another subset of AI, employs artificial neural networks with multiple layers to process data, excelling in tasks like image recognition and natural language understanding.
* **Generative AI**, closely related to deep learning, produces new content (text, summaries, queries) from patterns in training data, often using large language models (LLMs).
* **LLM**. Large language model. A model trained on large amounts of text to understand and generate language.
* **Machine learning (ML)**, a subset of AI, involves training machines to learn from data without explicit programming, improving performance over time. Within ML, there are various types: supervised learning, unsupervised learning, semi-supervised learning, and reinforcement learning, each suited for different problem settings such as classification, regression, and clustering.
* **MCP**. Model Context Protocol. An open standard that lets AI clients connect to external tools and data through a common interface.
* **Pattern learning** is fundamental to machine learning and deep learning, where algorithms discern patterns in data to make predictions or classifications.
* **Skill**. A reusable set of instructions that guides an AI agent through a class of tasks, such as the sumo-investigator skill for Claude Code.
* **Tool**. A capability exposed by an MCP server or agent framework that an AI agent can call to perform a specific action, such as running a search, reading a file, or executing a query.

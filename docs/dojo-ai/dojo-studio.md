---
id: dojo-studio
title: Dojo Studio
sidebar_label: Configure Agents in Dojo Studio ✨
description: Use Dojo Studio to create and configure Sumo Logic agents, including their instructions, knowledge, memories, access, integrations, and tasks.
keywords:
  - Dojo Studio
  - Dojo AI
  - SOC Analyst Agent
  - Root Cause Agent
  - custom agents
  - agent instructions
  - agent knowledge
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Dojo Studio is the part of Sumo Logic Dojo AI where you create, configure, and manage the AI agents that work as teammates on your team. To open it, go to **Dojo AI** > **Studio**. Each agent runs the tasks you give it, such as investigating observability alerts and Cloud SIEM Insights. Sumo Logic provides two agents, the SOC Analyst Agent and the Root Cause Agent, and you can also create your own [custom agent](#custom-agents), which is in public preview.

DojoAI is on by default. If an administrator has turned off **AI features** in [Feature Management](/docs/dojo-ai/about/#feature-management), these capabilities are unavailable until it's turned back on.

In Dojo Studio, you set up each agent's identity, context, access, and operations. Tune how it works with your own instructions, knowledge, and integrations, and add tasks as its responsibilities grow.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/studio.png')} alt="Dojo Studio page showing the SOC Analyst Agent and Root Cause Agent cards" style={{border: '1px solid gray'}} width="800" />

## How an agent works

An agent has four parts, which you set up in Dojo Studio:

| Part | What it does | Settings |
|:--|:--|:--|
| **Identity** | Who the agent is, and whether it is on. | [General](#general-settings) |
| **Context** | What the agent knows and how it works. | [Instructions](#instructions), [Knowledge](#knowledge), [Memories](#memories), [Skills](#skills) |
| **Access** | Who can use or manage the agent, and what it can reach. | [Permissions](#permissions), [Sharing](#sharing), [Integrations](#integrations) |
| **Operations** | When the agent runs, and how much. | [Tasks](#tasks), [Volume & Overage](#volume-and-overage) (SOC Analyst Agent only) |

Together, these decide how an agent investigates. Its tasks decide when it runs, its context shapes what it does, and its access limits what it can reach.

## Types of agents

### Sumo Logic-provided agents

Sumo Logic provides two agents:

* **SOC Analyst Agent**. Investigates and triages security signals, such as Cloud SIEM Insights, and recommends next steps.
* **Root Cause Agent**. Investigates observability alerts and delivers an evidence-backed root cause.

You can configure how each agent works, but you cannot change its name, description, or avatar. Select an agent in Dojo Studio to open its settings.

### Custom agents

:::info
Custom agents are in public preview.
:::

Custom agents are agents you build for your own team's work, alongside the Sumo Logic-provided SOC Analyst Agent and Root Cause Agent. For example, you might create an agent that triages alerts for one service or follows your team's escalation process. You can start from scratch or from an existing template. To decide whether you need one, see [When to create a custom agent](#when-to-create-a-custom-agent).

Like the Sumo Logic-provided agents, a custom agent has its own instructions, knowledge, memories, skills, integrations, tasks, permissions, and sharing settings. Unlike them, you can also edit its name, description, and avatar.

#### When to create a custom agent

Create a custom agent when a team, business unit, or customer environment needs an agent dedicated to its own domain and access boundaries.

If you only want an existing agent to handle additional workloads, such as monitoring more alerts or posting to another channel, update that agent's [tasks](#tasks) or [integrations](#integrations) instead.

A custom agent is a good fit when:

* **Your team owns a specific domain**. When a team manages distinct services or customer environments with dedicated runbooks, escalation paths, and triage criteria, a custom agent works from those rules rather than generic defaults.
* **Your team needs independent control**. A team can update its agent's instructions, knowledge, skills, and integrations as practices evolve, without coordinating changes with other teams that share a Sumo Logic-provided agent.
* **Investigations benefit from focused memory**. Agents automatically retain memories from past runs. Keeping runs scoped to one domain keeps learned patterns relevant to that team's systems instead of mixing them with unrelated workloads.
* **You need isolated data and tool access**. Separate customers, regions, or business units often need strict boundaries around what an agent knows and can access. Each custom agent has its own knowledge, memories, and integrations, and runs automated investigations with its owner's Sumo Logic role permissions. For how permissions work in interactive chats, see [Permissions](#permissions).

#### Examples of custom agents

The following scenarios show how teams use custom agents for observability and security.

**Observability: service-owning teams**

* **Checkout team**. Most checkout incidents trace back to feature flag changes. A custom agent configured with the Checkout team's dependency map and Slack integration checks recent flag changes first, drafts a post in the team's channel, and recommends paging the Checkout on-call.
* **Platform team**. The Platform team manages shared Kubernetes clusters. Its agent references the team's runbooks in knowledge to check shared dependencies, such as DNS and the service mesh, before investigating individual services.

**Security: customer, region, or business unit isolation**

* **Managed Security Service Provider (MSSP)**. You manage several customers from a single org. Each customer has unique scanners, maintenance windows, and alert exceptions. A dedicated agent per customer makes investigations reflect that customer's environment and approved exceptions.
* **Multi-SOC enterprise**. Regional Security Operations Centers (SOCs) use different on-call rotations, ticketing tools, and local exceptions. Each SOC manages its own agent, with localized integrations and sharing permissions, tuned to regional workflows.

#### Roles and permissions

By default, everyone in your org can create custom agents. To control who can create them, an administrator can turn on the **Dojo AI role-based access** setting in **Administration** > **Feature Management**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/feature-management.png')} alt="Feature Management page with the Dojo AI role-based access feature enabled" style={{border: '1px solid gray'}} width="800" />

The setting is a toggle with two states:

* **Off (default)**. Everyone in your org can create agents.
* **On**. You need the **Administer Dojo AI** capability to create a custom agent. You can find it under **Users and Roles** > **DojoAI**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/administer-dojo-ai-role.png')} alt="Create New Role panel with the Administer Dojo AI capability selected under Dojo AI" style={{border: '1px solid gray'}} width="548" />

#### Create a custom agent

1. Go to **Dojo AI** > **Studio** > **Create Agent**.
1. Add a name, description, and avatar image. Optionally, start from an existing template.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/create-agent.png')} alt="Create Agent dialog with Name, Description, optional Template, and Avatar fields and the Create button" style={{border: '1px solid gray'}} width="500" />
1. Click **Create**.

After you create the agent, set up its context and access and add a task. See [How an agent works](#how-an-agent-works).

## Agent settings

To open an agent's settings:

1. Go to **Dojo AI** > **Studio**.
1. Click an agent, such as **SOC Analyst Agent** or **Root Cause Agent**.

The settings page shows the agent's **Status**, **Owner**, and **Publisher** at the top. Settings are grouped in the left navigation by the four parts in [How an agent works](#how-an-agent-works).

Together, instructions, knowledge, memories, and skills make up an agent's context. The agent uses this context on each run to tailor its work to your environment and your team's practices.

### General settings

The **General** page shows the agent's basic profile information, visible to your team. For any agent, Sumo Logic-provided or custom, you can change the following settings:

* **Enabled**. Turns the agent on or off. A disabled agent stops chatting and running its tasks. Its settings and activity history are preserved.
* **Memory**. Controls whether the agent uses and adds [memories](#memories). When off, the agent does not use or add memories. Existing memories are kept.

For Sumo Logic-provided agents, the name, description, and avatar are set by Sumo Logic and cannot be edited. For custom agents, you can edit them.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/general.png')} alt="General settings page for the SOC Analyst Agent showing the Enabled and Memory toggles" style={{border: '1px solid gray'}} width="800" />

### Instructions

:::note
Account administrators and users with manage access to the agent can add instructions.
:::

Instructions tell an agent how your team works, such as escalation paths, conventions, and what to avoid. The agent follows your instructions on every run. Sumo Logic also gives each agent built-in instructions, including safety guardrails. These are always applied and are not shown or editable.

To add instructions:

1. Open the agent's settings and click **Instructions**.
1. In **Additional instructions**, enter your guidance.
1. **Save** your changes.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/instructions.png')} alt="Instructions page showing the Additional instructions text box with a sample rule" style={{border: '1px solid gray'}} width="800" />

#### Write effective instructions

Instructions have the highest priority among the context an agent uses, so keep them concise and specific. Instructions can be up to 12,000 characters, but shorter instructions are easier for the agent to follow and for your team to maintain.

Good instructions:

* **Describe behavior, not facts.** Tell the agent what to do, prioritize, or avoid.
* **Are specific and actionable.** "Escalate Critical Insights on production hosts to the on-call lead" works better than "Be careful with important alerts."
* **Stay consistent.** Instructions that conflict with each other make the agent's results less predictable.

The following are examples of instructions:

* "Put the recommended next step first in every summary, and write it in plain language."
* "If the likely cause is a third-party service, recommend opening a vendor ticket instead of escalating to the internal on-call engineer."

##### Sample instructions: customizing the SOC Analyst Agent

```
CONTEXT
We are a mid-size fintech. Our crown jewels are the payment
processing servers and the production customer database. Treat any
alert touching these as one severity level higher than the default.

EXCEPTIONS
- Do not escalate failed logins for service accounts named
  svc-batch-* unless failures exceed 50 in an hour.
- Before calling any scanning or admin-tool activity malicious,
  check it against the approved-activity knowledge.

PRIORITIES
- Alerts involving VIP or privileged accounts always get a full
  investigation, even at low base severity.
- If an alert involves possible data exfiltration from the
  customer database, recommend paging the on-call incident
  commander immediately.

TOOLS
- Slack (#soc-escalations): Draft a post tagging @soc-oncall when
  the AI verdict is Malicious, or for any crown-jewel alert. Lead
  with verdict, affected assets, and severity. Keep posts under
  100 words. No customer PII. The analyst reviews and sends.
```

##### Sample instructions: creating a new agent for your team, based on the Root Cause Agent

```
ROLE
You are the Checkout On-Call Triage agent. When a Checkout monitor
fires, give the on-call engineer a likely cause and evidence in
under two minutes.

SCOPE
In scope: checkout-api, payment-gateway, cart-service, auth-proxy
(prod only). For anything else, name the owning team from the
service map and stop.

HOW TO INVESTIGATE
1. Read the alert and its firing history with Monitor Reader.
2. Check for deploys AND feature flag changes in the last 60
   minutes. Flag changes cause more of our incidents than deploys.
3. Check dependencies in this order: payment-gateway, cart-service
   Redis, auth-proxy.
4. Check the known-noise list before calling anything an anomaly.

HOW TO ANSWER
- Line 1: verdict (deploy/flag, dependency, load, or inconclusive)
  and your confidence.
- Then 2-3 pieces of evidence with query links.
- End with one next step from the runbooks, and say who to page if
  the SLO sheet marks this SEV1 or SEV2.
- If evidence is thin, say "inconclusive" and list what you could
  not check.

GUARDRAILS
- Read-only. Never roll back, change flags, or silence monitors.
- Redact emails, card numbers, and user IDs from log excerpts.
- Offer a most likely cause, not a confirmed root cause.
```

#### Instructions and knowledge

Use instructions for behavior, and use [knowledge](#knowledge) for reference material. To decide where something belongs, ask whether it changes how the agent behaves or gives the agent something to look up. For a procedure you want the agent to follow the same way each time, use a [skill](#skills).

| | Instructions | Knowledge |
|:--|:--|:--|
| **What it is** | Rules for how the agent behaves. | Facts, patterns, and practices the agent looks up. |
| **Use it for** | Priorities, escalation paths, output style, and what to avoid. | Runbooks, lists of authorized scanners, maintenance windows, service dependencies, and past incidents. |
| **When it applies** | On every run. | Retrieved as context at investigation time. |
| **Cited in results** | No. | Yes. The agent shows which entries it used. |
| **Example** | "Before calling scanning activity malicious, check whether the source is an approved scanner." | "10.0.50.12 is our vulnerability scanner. Do not flag brute-force alerts from this host." |

### Knowledge

:::note
Adding, changing, or deleting knowledge requires the Administrator role or Manage access to the agent. For the SOC Analyst Agent, the Manage SOC Analyst Settings (`cseManageSocAnalystSettings`) role capability also works.
:::

Agent Knowledge lets administrators and users with Manage access give DojoAI agents the facts, patterns, and practices that normally live only in your team's heads. You teach the agent once, and it keeps that context across sessions and applies it to every investigation. Agent Knowledge is part of Dojo Studio, where you manage your DojoAI agents. It is available for the SOC Analyst Agent, the Root Cause Agent, and custom agents (public preview).

Without knowledge, an agent reasons from your telemetry and the model's general knowledge alone, so it cannot know your environment, such as which IP address is your vulnerability scanner or which service names refer to the same system.

Knowledge applies to any agent, including the SOC Analyst Agent, the Root Cause Agent, and custom agents, in two places:

* **Auto-investigation**. The knowledge is applied automatically as the agent investigates each alert or Insight that triggers one of its tasks.
* **Manual investigation**. When a user manually triggers an investigation, such as from a Cloud SIEM Insight, the same knowledge is in context.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge.png')} alt="Knowledge page showing the item count, suggestions for what to add, and a table of knowledge items" style={{border: '1px solid gray'}} width="800" />

#### What you can teach your DojoAI agents

You can teach your DojoAI agents organizational information you want it to remember going forward, such as the following:

* **Environment**. The standing facts about how your organization is set up, how it normally behaves, and what it is required to meet. [See example entries](#your-environment).
* **Operational workflows**. The procedures and standards your team follows when it investigates and resolves incidents. [See example entries](#operational-workflows).
* **Historical learning and team judgment**. Specific past incidents, and the recurring patterns your team has learned to recognize. [See example entries](#historical-learning-and-team-judgment).

Start with the facts that most often send an investigation the wrong way: which internal IP addresses, accounts, and services are expected to behave unusually, your maintenance and deploy windows, and the alert patterns your team already knows the cause of. Then add the runbooks that define how your team investigates. If you want a procedure followed the same way each time, save it as a [skill](#skills).

#### How to add an agent knowledge source

To add knowledge:

1. In the left navigation, click **DojoAI** > **Studio**, then click the agent, such as **SOC Analyst Agent**, **Root Cause Agent**, or a custom agent.
1. Click **Knowledge** > **Add Knowledge**, then select a source type: text input or a file (TXT, MD, PDF, or CSV). On this page, you can also view, edit, and delete existing knowledge sources.
1. If you choose text input (**Add text**), enter a **Name**, then under **Content**, type the fact, pattern, or practice. Click **Save** when you're done.
1. If you choose a file (**Upload file**), select a TXT, MD, PDF, or CSV file from your computer, then click **Save**.

See [Example knowledge sources](#example-knowledge-sources) for more sample knowledge source entries.

Whenever your knowledge shapes an investigation, the agent surfaces which entries it drew on so a verdict is never a black box. Open the alert or Insight the agent investigated and scroll down in the agent's analysis, such as the **AI Analysis** panel of a Cloud SIEM Insight. A **Knowledge used** section lists every entry the agent applied, with a short description of each. Click any entry to page through the full set.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge-used.png')} alt="Cloud SIEM Insight with the Knowledge used section listing the knowledge entries the agent applied" style={{border: '1px solid gray'}} width="500" />

#### How knowledge changes take effect

Knowledge does not retrain the agent's model. It is retrieved and applied as context at investigation time, so you can update or remove an item and the next investigation reflects the change. New knowledge takes effect on the next investigation that runs after you save it. Saving knowledge does not re-run past investigations.

#### Example knowledge sources

The following examples show the kind of knowledge you can add for each category.

##### Your environment

The standing facts about how your organization and systems are set up, how they normally behave, and what they are required to meet.

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Vulnerability scanner | 10.0.50.12 is our Nessus scanner. We rotate the IP every 30 days. Do not flag high-severity brute-force or port-scan alerts from this host. |
| Maintenance windows | Sunday maintenance windows run 0100–0500 UTC. Automated patching routinely triggers EDR alerts on Host-041 during this window. |
| Known-safe user behavior | User jsmith is a penetration tester who routinely runs Kali Linux tools and Mimikatz from the 192.168.5.0/24 management subnet. This is authorized. |
| Corporate VPN ranges | Our corporate VPN is Zscaler ZPA. Sign-ins from the ASN `Zscaler-ZPA-APAC` are expected, and they often geolocate to Singapore or Tokyo regardless of where the user is. |
| Executive travel | Executive v_rossi travels frequently to APAC. Legitimate logins from Tokyo or Singapore IP blocks are expected during non-US business hours. |
| Backup vendor activity | Backup vendor Datto uses account svc-datto-backup daily at 0200 UTC to modify shadow copies. Do not flag this as ransomware behavior. |
| Legacy system exception | Host-102 is a legacy payroll server running an unpatchable OS. Isolate it from outbound internet traffic and ignore normal OS-version vulnerability flags. |
| Policy exception | Remote root SSH access is forbidden by policy SEC-04 except on Host-009, which holds an approved regulatory waiver due to legacy hardware constraints. |
| Recurring alert noise | Qualys triggers high-severity brute-force alerts on domain controllers every Tuesday at 2300 UTC during scheduled network discoveries. This is expected. |
| Entity name mapping | The core payment processing API is tagged as pay-gateway-prod in application performance logs, but appears as pgw_v2 in API gateway logs and PAYMENT-SVC in incident tickets. Treat these three strings as the exact same entity to avoid missing cross-tier log events. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Known-noisy signals | TLS certificate expiry warnings for `*.staging.internal` are noise because staging certs are rotated manually each quarter. Only escalate warnings for `*.prod.internal`. |
| Change windows | Kubernetes node upgrades run the first Wednesday of each month, 0300-0500 UTC. Brief pod restarts and short-lived 5xx bursts on any service during this window are expected. |
| Silent dependencies | Every batch job (invoicing, reporting, data sync) runs on one scheduler, `batch-runner`. If it stalls, jobs go missing, and the logs show no errors, only an absence of expected runs. |
| Entity name mapping | The payment API is `pay-gateway-prod` in APM, `pgw_v2` in API gateway logs, and `PAYMENT-SVC` in incident tickets. Treat all three as one service so cross-tier evidence is not missed. |
| Service dependencies | `search-api` depends on `elasticsearch-prod` and `feature-flag-svc`. Slow or empty search results usually start with Elasticsearch JVM heap pressure, so check that before looking at the API. |
| Services with no failover | `edge-proxy` and `orders-db` each run as a single primary with no automatic failover. Errors in their logs describe a full outage, not partial degradation. |
| Data location quirks | Audit events for `export-service` are stored under `_sourceCategory=prod/export/audit`, not in the default application index. Kubernetes events stay in-cluster for only one hour, and older events are in the `k8s_events_archive` index. |
| SLOs and thresholds | `auth-svc` has a 99.95% availability SLO. `image-resizer` p95 latency of 800 ms is normal because of cold starts. |

##### Operational workflows

The procedures and standards your team follows when it investigates and resolves incidents.

:::note
Existing runbooks work here as they are. The impossible-travel runbook below is also shown as a skill, so you can compare the two. If you want the agent to follow a procedure in a consistent order and answer format, see [Turn a runbook into a skill](#turn-a-runbook-into-a-skill).
:::

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Postmortem requirements | Our postmortem process requires a root-cause writeup before closing any P1. |
| Investigation steps | To investigate unauthorized AWS IAM creation alerts, run the CloudTrail query for EventName 'CreateUser', correlate with the source IP, and verify against the Jira change queue. |
| Remediation workflow | To handle suspected phishing alerts, extract the header 'X-Distribution-List', check the attachment hash on VirusTotal, and run the O365 'Search-Mailbox' script to purge duplicates. |
| Investigation runbook | For an impossible-travel alert, first pull the last five Okta sign-ins and record the ASN for each, not just the geolocation. If every ASN matches the approved corporate VPN ranges (listed on Confluence page NET-114), close as expected. Otherwise, check whether MFA was satisfied, whether a new device appeared, and whether privileged actions followed within an hour. Report the verdict (expected, suspicious, or compromised), the two strongest pieces of evidence, and one next step. If the verdict is suspicious or compromised, open a ticket in Jira project `SEC-INCIDENT` and page the on-call lead. |
| Fraud investigation procedure | When triaging fraudulent B2B payout redirects, searching for standard webhook_updated events yields false negatives. Query tenant_config_change where attribute = "callback_endpoint_v2". Cross-reference b2b_admin_audit logs for the same session_id or user_id to check if the modification was preceded by mfa_bypass_flag = true or an MFA-skipped session event within 30 minutes prior to the change. |
| Data exfiltration detection | When investigating mass data exfiltration on cloud storage, querying standard CloudTrail GetObject logs returns zero results because applications access storage through our custom proxy. Always search data_proxy_access where operation_type = "stream_export", and aggregate sum(bytes_sent) > 5 GB per session_token (or user_id) over a rolling 1-hour window to detect unauthorized bulk exports. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Change correlation | `cart-service` deploys go through Argo CD. Treat any deploy or config change within 30 minutes of a latency alert as the leading hypothesis, and pull the diff from Argo CD. |
| Crash loop sizing | For a pod in `CrashLoopBackOff`, a last termination reason of `OOMKilled` means the memory limit is too low. Size the new limit from the 7-day p95 memory usage. |
| Route-level latency | `cart-service` traces record the HTTP route in the `http.route` attribute. When latency is high, break it down by `http.route` to see whether one endpoint or all of them are slow. |
| Rollback criteria | If a feature-flagged release pushes error rate above 2% for 5 minutes, recommend disabling the flag in LaunchDarkly first and confirm recovery before considering a redeploy. Notify the flag owner in the Slack channel #releases. |
| Escalation path | If an RCA points to a third party such as Cloudflare or Twilio, open a ticket in Jira project `VENDOR-INCIDENT`, link the vendor status page, and page the on-call incident commander. Do not page the internal service team. |

##### Historical learning and team judgment

Specific past incidents, and the recurring patterns your team has learned to recognize.

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Past incident resolution | The Nov 12 authentication spike was resolved by rotating the API credentials for svc-deploy. Any similar spike on that account should check for stale credentials first. |
| Known false-positive pattern | Friday brute-force spikes on domain controllers are usually the scheduled pentest run by the security team. Confirm timing before escalating. |
| Post-mortem lesson | INC-2025-089: A rogue scheduled task named OneDriveUpdate bypassed triage because analysts assumed it was a native app. Inspect all newly registered tasks regardless of naming conventions. |
| Forensic heuristic | TrueBot campaigns consistently use renamed 7z.exe binaries for exfiltration. Check file entropy and headers, not just the extension. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Past incident resolution | The Aug 19 burst of 502s on `mobile-gateway` was fixed by raising the load balancer idle timeout from 60s to 120s. For short, repeating 502 bursts on long-lived connections, check idle timeouts first. |
| Post-mortem lesson | INC-2026-031: Dashboards stayed green while `notification-worker` silently stopped sending, because the health check only tested that the process was up. When users report missing emails or pushes but health is green, check queue depth and consumer lag directly. |
| Failure signature | A sudden drop in log volume from a service usually means the service or its log shipper stopped, not that errors went away. Check agent heartbeat before concluding it is healthy. |
| Correlation heuristic | Simultaneous 5xx spikes across unrelated services point to a shared dependency such as CoreDNS, the service mesh, or the identity provider. Check those before investigating each service separately. |
| Slow-burn pattern | Query latency on `orders-db` that creeps up over weeks while traffic stays flat has historically meant table bloat after autovacuum fell behind. Dead tuple counts on the largest tables were elevated each time. |

#### Limitations

* **Plain text entry limit**. For the **Add text** source option, only plain text is supported. Up to 10,000 characters per entry. Each knowledge source item works best when it covers one concept and references specific names, IPs, patterns, or procedures your team actually uses.
* **File types and limits**. For the **Upload file** source option, only TXT, MD, PDF, and CSV files are supported. Up to 5 MB per file and up to 50 files in total.
* **Security guardrails**. Security guardrails on knowledge content are planned for upcoming phases.
* **No containment actions**. The agent does not take or execute containment or remediation actions based on knowledge. See [Can the agent take containment actions on its own?](/docs/dojo-ai/agents/soc-analyst-agent/#can-the-agent-take-containment-actions-on-its-own) in the SOC Analyst Agent documentation.
* **Scoped to the agent**. Knowledge belongs to the agent you add it to, and only that agent can use it. For example, if your organization has a custom Root Cause Agent for the payments service and another for the platform service, knowledge added to one is not available to the other. To use the same information in more than one agent, add it to each agent.
* **Audit logging for knowledge**. A comprehensive record of who added or changed a fact, and when, is not yet available. Planned for a later phase.

### Memories

:::info
This feature is in Public Preview. It is available to all customers, but it may not behave as described in every case.
:::

Memories are what an agent learns from its runs and from feedback. When memory is on, the agent adds memories as it works and uses them in future runs. When a memory shapes an investigation, the agent cites it under **Knowledge used** in its analysis, so you can see when one influenced a result. **Knowledge used** lists both the knowledge you added and the memories the agent learned.

* **Memory creation notifications**. When the agent creates a memory, you are notified in the agent experience, both during auto-investigations and in conversations. If the agent creates a memory while investigating an alert or Insight, a **Memory created** section appears alongside **Knowledge used** in the agent's analysis. The **Memory created** card shows the memory title and summary, the date it was saved, and **Update** and **Forget** actions.
* **Verify and correct**. Check what the agent learned and correct it. Click **Update** or **Forget** on the card when the memory is created, or manage memories later in Dojo Studio.
* **Available in conversations**. An agent's memories are available when you talk to that agent, including in Mobot, the personal assistant.
* **Scoped to the agent**. Each agent uses only the memories it created.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/memory-created.png')} alt="Memory created card showing the memory title, summary, saved date, and Update and Forget buttons" style={{border: '1px solid gray'}} width="400" />

To review what an agent has learned, ask directly in conversation with an agent, or go to **DojoAI** > **Studio**, click the agent, and then click **Memories** in the left navigation. The **Memories** page on Dojo Studio shows an AI-generated summary of what the agent has learned over time, organized by topic. Click the refresh icon to refresh the summary. To explore or change what the agent has learned, click **Ask Mobot**, or select a suggested question, such as "What has it learned this week?" or "Are any of its memories out of date?" In the Mobot conversation, you can ask Mobot to update or delete a memory.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/memories.png')} alt="Memories page showing an AI summary of what the agent has learned and suggested questions to ask Mobot" style={{border: '1px solid gray'}} width="800" />

:::note
To stop an agent from using and adding memories, turn off **Memory** in [General settings](#general-settings).
:::

### Skills

A skill packages a procedure your team repeats, so the agent follows your approach whenever it is relevant instead of working out the steps on its own.

Without a skill, the agent decides for itself which checks to run first and how to present the result, so two investigations of the same kind can take different routes. A skill tells the agent which route your team prefers.

Skills are read as context when the agent runs. They do not change the underlying model, and your data is not used to adjust it.

Skills add value in three ways:

* **Consistency**. The agent is guided to start with the same first check and to answer in the same shape, so analysts and on-call engineers know where to look. The agent still uses judgment, so results will not be identical on every run.
* **Scope**. A skill is used when it is relevant to the investigation. A 10-step procedure for one scenario does not take up room in instructions that apply to every run.
* **Maintainability**. Your team can name, review, and update a procedure in one place.

|  | Instructions | Knowledge | Skills |
|:--|:--|:--|:--|
| **Answers** | How should the agent behave? | What should the agent know? | How does the agent do this task? |
| **Applies** | Every run. | Retrieved at investigation time. | When relevant to the investigation. |
| **Example** | "Lead every summary with the recommended next step." | "10.0.50.12 is our vulnerability scanner." | The steps to review an impossible-travel Insight. |

A useful test: knowledge is what the agent looks up, and a skill is what the agent carries out. Skills can point to knowledge, so the facts stay in one place. For example, a skill can say "compare the ASN to the approved VPN ranges in knowledge" without copying the ranges.

#### View and add skills

The **Skills** page lists the skills available to the agent, along with each skill's origin, scope, and last update.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/skills.png')} alt="Skills page listing the Sumo Logic Core skill managed by Sumo Logic" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic Core**. Managed by Sumo Logic and available to all agents. It covers capabilities every agent draws on for security and observability work. Sumo Logic maintains and expands it over time. You cannot edit it.
* **Custom skills**. Skills you write yourself. Click **Add Skill**, then enter a name, a short description, and what the skill does.

#### Example skills

Each example shows the three fields you enter in **Add Skill**.

##### Security examples

**Impossible-travel review (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Impossible travel review |
| **Short description** | Decide whether an impossible-travel Insight is a compromised account or expected VPN behavior. |
| **What the skill does** | 1. Pull the user's last five Okta sign-ins and record the ASN for each, not just the geolocation.<br/>2. Compare each ASN to the approved corporate VPN ranges in knowledge. If all match, conclude "expected" and stop.<br/>3. Otherwise, check whether MFA was satisfied, whether a new device appeared, and whether privileged actions followed within an hour.<br/>4. Report the verdict (expected, suspicious, or compromised), the two strongest pieces of evidence, and one next step. If the verdict is suspicious or compromised, open a ticket in Jira project `SEC-INCIDENT` and page the on-call lead. |

**Value added**. The skill guides the agent to check the ASN first, so a login that geolocates to Singapore but comes from your VPN exit node is quickly recognized as expected.

**Same runbook as knowledge**. The same runbook, added as knowledge, is under [Operational workflows](#operational-workflows). As knowledge, the agent looks it up and cites it. As a skill, the agent follows it in the same order and answer format each time.

**Phishing triage (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Phishing triage |
| **Short description** | Size the blast radius of a suspected phishing email. |
| **What the skill does** | 1. Extract the sender, reply-to, subject, and any URLs or attachment hashes.<br/>2. Check URLs and hashes against available reputation sources. If none are connected, say so.<br/>3. Find every other recipient of the same message.<br/>4. Check proxy and DNS logs for clicks from those recipients.<br/>5. Report the verdict, the number of recipients and clicks, and the accounts to review first. |

**Value added**. "Is this email bad?" is rarely the question that sets severity. "Who else got it, and who clicked?" is. The skill steers the agent to answer that second question in every investigation.

##### Observability examples

**Post-deploy regression check (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Post-deploy regression check |
| **Short description** | Find out whether a latency or error alert was caused by a recent change. |
| **What the skill does** | 1. Compare the alert start time to the last deploy and the last feature flag change.<br/>2. If either falls within the change window set in knowledge, treat it as the leading hypothesis and pull the diff.<br/>3. If neither does, break the metric down by route to see whether one endpoint or all of them are affected.<br/>4. Open the slowest traces and name the span that accounts for most of the time.<br/>5. Report the likely cause, your confidence, and what you could not check. |

**Value added**. Changes are a common cause of incidents, so the skill directs the agent to check them first. The investigation starts with the most likely cause.

**Crash loop diagnosis (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Crash loop diagnosis |
| **Short description** | Explain why a pod is restarting and recommend a fix. |
| **What the skill does** | 1. Read the last termination reason first.<br/>2. If it is `OOMKilled`, compare the memory limit to 7-day p95 usage and recommend a new limit.<br/>3. If it is a non-zero exit code, read the last 100 log lines from the previous container and look for config or startup errors.<br/>4. Check whether the restarts fall inside a known change window in knowledge before calling them abnormal.<br/>5. Report the cause and one recommended action. |

**Value added**. The skill guides the agent to start from the termination reason, which separates a sizing problem from a bad config, so the answer ends with a concrete recommendation.

#### Turn a runbook into a skill

Consider a skill when:

* **You want a consistent route**. The same first check and the same answer shape on a recurring kind of investigation.
* **The runbook mixes facts and steps**. Put the steps in the skill and the facts in knowledge.
* **The runbook is written for a person**. Background, screenshots, and history help a reader but add length for the agent. A skill is a short version of the steps.

Keep it as [knowledge](#knowledge) when it is mostly reference, such as queries, names, and thresholds, or when you want the agent to cite it in its results.

#### Write effective skills

* **One procedure per skill**. "Impossible travel review" works. "Identity investigations" does not.
* **Name the task, not the team**. The name should say when the skill applies.
* **Say what should change the agent's next step**. For example, "If the ASN matches, conclude 'expected' and stop" is more useful than "check the ASN."
* **Define the output**. Say what the answer should lead with and what it should include.
* **Reference knowledge instead of copying it**. Facts that change belong in knowledge, so you update them once.

#### What skills do not do

A skill tells the agent what to do, not what it is allowed to do. It is guidance the agent reads, not a rule the system enforces, so the agent may adapt the steps to what it finds. A skill also cannot give the agent access it does not already have: a step that needs a tool still depends on the integration being connected and the tool being permitted, and the agent still runs within its owner's permissions. For hard limits such as "never change a flag," rely on those settings, not skill text.

### Permissions

The **Permissions** page shows the roles an agent works with in Sumo Logic and the permissions those roles grant. To control who can use or manage an agent, see [Sharing](#sharing).

<img src={useBaseUrl('img/dojo-ai/dojo-studio/permissions.png')} alt="Permissions page for the Root Cause Agent showing the owner, the Change Ownership button, and a table of roles and permissions" style={{border: '1px solid gray'}} width="800" />

An agent never has more access than the person it acts for:

* **Scheduled and triggered runs**. These use the owner's permissions, so they can never see or do more than the owner can.
* **Chat**. In a Mobot conversation, the agent uses the permissions of the person chatting.
* **Visibility of results**. Anyone who can see an alert or Insight can see the agent's investigation and trace for it, including the context the agent used. They cannot interact with the agent unless it is shared with them.

Each agent has exactly one owner. The owner is the only person who can connect [integrations](#integrations). Users with the Administrator role can manage all agents by default.

By default, the SOC Analyst Agent and Root Cause Agent run with system-wide access. To control what an agent can access, assign an owner. The agent then inherits the owner's permissions when it investigates an alert or Insight.

#### Change the owner

Anyone with Manage access to the agent or the Administrator role can claim ownership. To change the owner of an agent, click **Permissions** > **Change Ownership**.

:::note
Before you claim ownership, make sure you have all the access the agent needs to perform investigations, because the agent runs with your permissions.
:::

<img src={useBaseUrl('img/dojo-ai/dojo-studio/change-ownership.png')} alt="Change Ownership dialog showing the current owner, the new owner, and a warning that the agent's integrations are disconnected" style={{border: '1px solid gray'}} width="800" />

### Sharing

The **Sharing** page shows who can use or manage the agent. Each person or role has one of two access levels:

* **Manage**. Edit all of the agent's settings, such as instructions, knowledge, skills, and tasks, and manage who has access. You can limit manage access to a small group of people.
* **Use**. Converse with the agent in Mobot and view its settings, read-only.

By default, **Your Entire Organization** has **Use** access, and the owner has **Manage** access.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/sharing.png')} alt="Sharing page for the Root Cause Agent listing the owner, the entire organization, and other users with their access levels" style={{border: '1px solid gray'}} width="800" />

To share an agent:

1. Click **Sharing** > **Share**.
1. In **Add people or roles**, select the users or roles to add.
1. Select **Manage** or **Use** from the access dropdown menu.
1. Click **Done**.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/share-agent.png')} alt="Share Agent dialog with the Manage and Use access levels in the dropdown menu" style={{border: '1px solid gray'}} width="500" />

To change someone's access, select a different level in the **Access** column of the **See who has access** list in the Share dialog. To remove a user's or role's access, click **Sharing** > **Share**, then remove them from the **See who has access** list. To transfer ownership of the agent, click **Change Ownership** next to the owner. Learn more in [Permissions](#change-the-owner).

### Integrations

:::info
This feature is in Public Preview. It is available to all customers, but it may not behave as described in every case.
:::

Integrations connect an agent to third-party systems, so the agent can access data and tools outside Sumo Logic. The **Integrations** page lists all the installed integrations available in the App Catalog, including both API and MCP integrations. Integrations are set per agent, so connect them separately for each agent that needs them.

:::note
Only the agent's owner can connect integrations. Other users with manage access can edit the agent's other settings but cannot add integrations. To connect an integration when you are not the owner, [change ownership](#change-the-owner) first. Changing ownership disconnects the agent's existing integrations.
:::

:::note
The **Integrations** tab is not available in Fed environments. Users in Fed environments do not see it in any agent.
:::

To connect an integration to an agent:

1. Open the agent's settings and click **Integrations**.
1. Click the integration you want to connect.
1. Select the resource to use:
   * If you already set up the integration in the App Catalog, select its resource and connect.
   * If you have not, click **Configure integration** to open the App Catalog page. Add the integration there, return to the agent, and select the resource.

For MCP-based integrations, you can connect directly to the third-party system and share access. The same connection also applies to that integration's page in the App Catalog.

#### Integration FAQs

##### Who can connect integrations for an agent, and whose resources does the agent use?

Only the agent's owner can add and connect integrations. The resources the owner provides are used only when the agent runs ambiently (on its own, without a user in the conversation).

When users talk to the agent through Mobot, the agent does not use the owner's resources. It acts with the permissions of the person in the conversation. Sharing an agent never gives other users access to the owner's connected accounts.

##### How do tool permissions work?

You can set a permission for each tool in an integration:

* **Always allow**. The agent uses the tool during ambient runs with no human approval.
* **Ask for approval**. The agent pauses and waits for a person to approve before it uses the tool.
* **Deny**. The agent cannot use the tool.

These settings apply only to ambient runs. In Mobot conversations, a human always approves actions, whatever the tool's setting.

##### How will I know if an integration connection fails?

If credentials expire, a connection drops, or an integration fails for any other reason, the agent does not show an alert. Sumo Logic is adding these failures to the audit logs so you can find them. To search the audit logs, use `_index=sumologic_audit_events`. Until the failures are logged, check your integration connections from time to time, especially for agents that run ambiently.

### Tasks

Tasks are the jobs an agent runs. Each task has its own instructions and trigger. Sumo Logic provides two built-in tasks, **Investigate new alerts** and **Triage new Insights**, and manages them for you. The **Tasks** page lists each task with its trigger, when it last ran, whether it is enabled, and when it was last updated.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/tasks.png')} alt="Tasks page listing a custom task and a task managed by Sumo Logic, with the Edit and Delete menu open" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic-managed tasks**. These show a **Managed by Sumo** label. You can edit only the trigger, for example to run the task only when an alert or Insight matches conditions you set.
* **Custom tasks**. To have an agent do more than a built-in task does, add a task based on a built-in task and provide additional instructions. For example, "When the investigation is complete, send a message to the #soc-alerts Slack channel."

#### Add a task

To add a task:

1. Click **Tasks** > **Add Task**.
1. Pick a pre-defined task from the library, then click **Next**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-library.png')} alt="Add Task dialog showing the task library with the Investigate new alerts and Triage new insights tasks" style={{border: '1px solid gray'}} width="500" />
1. Enter a **Name** for the task. In **Instructions**, add anything you want the agent to do on top of Sumo Logic's built-in instructions for the task. Your instructions run after the built-in instructions, which are not shown, and can be up to 12,000 characters.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-details.png')} alt="Add Task dialog showing the Name and Instructions text boxes and the trigger" style={{border: '1px solid gray'}} width="500" />
1. Set the **Trigger**, which is the event that starts the task. Choose how to apply it:
   * **Only run when matched**. The task runs only for alerts or Insights that match the conditions you add.
   * **Run on everything except**. The task runs on every alert or Insight except those that match the conditions you add.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-trigger.png')} alt="Add Task dialog showing trigger options Only run when matched and Run on everything except, with the Add condition button and the Enabled toggle" style={{border: '1px solid gray'}} width="500" />
   * Click **Add condition** to add a condition. Select the condition field and its value from the dropdown menus. For example, the SOC Analyst Agent can run only when the Insight severity is Critical or High.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-trigger-condition.png')} alt="Edit Task panel with a trigger set to run only when the Insight severity equals Critical or High" style={{border: '1px solid gray'}} width="800" />
1. Turn on **Enabled** to start running the task. New tasks are off by default.
1. Click **Save**.

Some tasks include a skill. When you add one, the task adds a bundled skill to the agent's skills, and the built-in instructions reference that skill by name.

If you leave the trigger empty, the task runs on every alert or Insight.

Tasks cannot have conflicting triggers. For example, if a task already runs on Critical Insight severity, you cannot create another task with the same trigger, and Dojo Studio shows an error. This keeps two tasks from running on the same event. To run only your version of a built-in task, enable your custom task and turn off the Sumo Logic-managed one.

#### Edit or delete a task

To edit or delete a task, click the three-dot menu at the end of its row, then click **Edit** or **Delete**. In the **Edit Task** panel you can change the name, instructions, and trigger of a custom task, or click **Delete** to remove it.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/edit-task.png')} alt="Edit Task panel showing the name and instructions of a custom task with Delete, Cancel, and Save buttons" style={{border: '1px solid gray'}} width="500" />

### Volume and overage

:::note
Volume and overage tracking is available for the SOC Analyst Agent only.
:::

For the SOC Analyst Agent, the **Volume & Overage** page tracks how many Cloud SIEM Insights the agent investigates. It also controls whether the agent may exceed its committed investigation volume, and by how much.

* **Daily allowance**. Your plan includes a daily allowance of Investigated Insights, metered per org. The allowance does not roll over, and it resets at midnight PST.
* **Automatic investigations**. When auto-investigation is on, the agent investigates Insights in the order they are generated, starting at the beginning of each day. After the daily allowance is reached, you can still investigate additional Insights manually.
* **Overage**. Investigations beyond the daily allowance draw credits from your existing subscription credit pool at your contract rate. All Investigated Insights consume credits, whether they are triggered automatically or manually, and regardless of the verdict.

:::note
To limit usage, you can restrict who can trigger manual investigations with the **Can trigger manual investigation** role capability, and you can add instructions or task triggers that keep the agent from running on low-signal Insights.
:::

### SOC Analyst settings in Dojo Studio

The SOC Analyst Agent settings you previously managed in Cloud SIEM are moving to Dojo Studio:

* **SOC Analyst Settings link**. Clicking **SOC Analyst Settings** on the **Insights** page now takes you to the SOC Analyst Agent in Dojo Studio.
* **Triggers, volume, and overage**. Your current settings migrate to [Tasks](#tasks) and [Volume and overage](#volume-and-overage).
* **Enable or disable the agent**. The SOC Analyst Agent toggle in **Feature Management** moves to the **Enabled** setting in [General settings](#general-settings).
* **Permissions**. Users with the Administrator role or the Manage SOC Analyst Settings capability get Manage access to the SOC Analyst Agent in Dojo Studio. By default, all users with the View CSE capability get Use access.

## FAQ

### What is the difference between a Sumo Logic-provided agent and a custom agent?

Sumo Logic provides the SOC Analyst Agent and the Root Cause Agent, which you can configure but not rename. A custom agent is one you build for your team, and you can also edit its name, description, and avatar. See [Types of agents](#types-of-agents).

### How do I create a custom agent?

Go to **Dojo AI** > **Studio** > **Create Agent**. See [Create a custom agent](#create-a-custom-agent).

### Who can create custom agents?

By default, everyone in your org. An administrator can limit it to users with the **Administer Dojo AI** capability. See [Roles and permissions](#roles-and-permissions).

### What is the difference between instructions and knowledge?

Instructions are rules for how an agent behaves, such as priorities, escalation paths, and what to avoid, and they apply on every run. Knowledge is reference material the agent looks up at investigation time, such as runbooks, approved scanners, and maintenance windows, and the agent cites the entries it uses. For a procedure the agent should follow the same way each time, see [What is the difference between knowledge and skills?](#what-is-the-difference-between-knowledge-and-skills).

### What is the difference between knowledge and skills?

Knowledge is what the agent looks up, such as facts, patterns, and runbooks, and the agent cites the entries it uses. A skill is a procedure the agent carries out, and the agent uses it when it is relevant to the investigation. Skills can point to knowledge, so facts such as VPN ranges stay in one place. See [Skills](#skills).

### Can I use the same knowledge in more than one agent?

Knowledge is scoped to the agent you add it to, so only that agent can use it. To use the same information in more than one agent, add it to each agent.

### How do I stop an agent from using and adding memories?

Turn off **Memory** in the agent's **General** settings. The agent then stops using and adding memories, and existing memories are kept.

### Can an agent access more than I can?

No. An agent never has more access than the person it acts for. Scheduled and triggered runs use the owner's permissions, and chat in Mobot uses the permissions of the person chatting.

### How do I control which alerts or Insights an agent investigates?

Edit the trigger of the agent's task on the **Tasks** page. You can set the task to run only when an alert or Insight matches conditions you add, or to run on everything except those that match.

## Additional resources

* [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/). The agent that Knowledge extends.
* [Mobot](/docs/dojo-ai/mobot). The conversational interface for Sumo Logic's AI agents.
* [AI and Machine Learning with Sumo Logic](/docs/dojo-ai). How the SOC Analyst Agent fits alongside Mobot, the Sumo Logic MCP server, and Sumo Logic's classical machine learning capabilities.

---
id: knowledge
title: Agent Knowledge
sidebar_label: Knowledge
description: Teach Dojo AI agents the facts, patterns, and practices of your team with agent knowledge, and copy example entries for security and observability.
keywords:
  - agent knowledge
  - Dojo Studio
  - Dojo AI
  - knowledge sources
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Agent Knowledge lets administrators and users with Manage access give DojoAI agents the facts, patterns, and practices that normally live only in your team's heads. You teach the agent once, and it keeps that context across sessions and applies it to every investigation. Agent Knowledge is part of Dojo Studio, where you manage your DojoAI agents. It is available for the SOC Analyst Agent, the Root Cause Agent, and custom agents (public preview).

:::info Required permissions
Adding, changing, or deleting knowledge requires the Administrator role or Manage access to the agent. For the SOC Analyst Agent, the Manage SOC Analyst Settings (`cseManageSocAnalystSettings`) role capability also works.
:::

Without knowledge, an agent reasons from your telemetry and the model's general knowledge alone, so it cannot know your environment, such as which IP address is your vulnerability scanner or which service names refer to the same system.

Knowledge applies to any agent, including the SOC Analyst Agent, the Root Cause Agent, and custom agents, in two places:

* **Auto-investigation**. The knowledge is applied automatically as the agent investigates each alert or Insight that triggers one of its tasks.
* **Manual investigation**. When a user manually triggers an investigation, such as from a Cloud SIEM Insight, the same knowledge is in context.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge.png')} alt="Knowledge page showing the item count, suggestions for what to add, and a table of knowledge items" style={{border: '1px solid gray'}} width="800" />

## What you can teach your DojoAI agents

You can teach your DojoAI agents organizational information you want it to remember going forward, such as the following:

* **Environment**. The standing facts about how your organization is set up, how it normally behaves, and what it is required to meet. [See example entries](/docs/dojo-ai/configure-agents/knowledge#your-environment).
* **Operational workflows**. The procedures and standards your team follows when it investigates and resolves incidents. [See example entries](/docs/dojo-ai/configure-agents/knowledge#operational-workflows).
* **Historical learning and team judgment**. Specific past incidents, and the recurring patterns your team has learned to recognize. [See example entries](/docs/dojo-ai/configure-agents/knowledge#historical-learning-and-team-judgment).

Start with the facts that most often send an investigation the wrong way: which internal IP addresses, accounts, and services are expected to behave unusually, your maintenance and deploy windows, and the alert patterns your team already knows the cause of. Then add the runbooks that define how your team investigates. If you want a procedure followed the same way each time, save it as a [skill](/docs/dojo-ai/configure-agents/skills).

## How to add an agent knowledge source

To add knowledge:

1. In the left navigation, click **DojoAI** > **Studio**, then click the agent, such as **SOC Analyst Agent**, **Root Cause Agent**, or a custom agent.
1. Click **Knowledge** > **Add Knowledge**, then select a source type: text input or a file (TXT, MD, PDF, or CSV). On this page, you can also view, edit, and delete existing knowledge sources.
1. If you choose text input (**Add text**), enter a **Name**, then under **Content**, type the fact, pattern, or practice. Click **Save** when you're done.
1. If you choose a file (**Upload file**), select a TXT, MD, PDF, or CSV file from your computer, then click **Save**.

See [Example knowledge sources](/docs/dojo-ai/configure-agents/knowledge#example-knowledge-sources) for more sample knowledge source entries.

Whenever your knowledge shapes an investigation, the agent surfaces which entries it drew on so a verdict is never a black box. Open the alert or Insight the agent investigated and scroll down in the agent's analysis, such as the **AI Analysis** panel of a Cloud SIEM Insight. A **Knowledge used** section lists every entry the agent applied, with a short description of each. Click any entry to page through the full set.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge-used.png')} alt="Cloud SIEM Insight with the Knowledge used section listing the knowledge entries the agent applied" style={{border: '1px solid gray'}} width="500" />

## How knowledge changes take effect

Knowledge does not retrain the agent's model. It is retrieved and applied as context at investigation time, so you can update or remove an item and the next investigation reflects the change. New knowledge takes effect on the next investigation that runs after you save it. Saving knowledge does not re-run past investigations.

## Limitations

* **Plain text entry limit**. For the **Add text** source option, only plain text is supported. Up to 10,000 characters per entry. Each knowledge source item works best when it covers one concept and references specific names, IPs, patterns, or procedures your team actually uses.
* **File types and limits**. For the **Upload file** source option, only TXT, MD, PDF, and CSV files are supported. Up to 10 MB per file. Each agent can have up to 50 knowledge sources in total.
* **Security guardrails**. Security guardrails on knowledge content are planned for upcoming phases.
* **No containment actions**. The agent does not take or execute containment or remediation actions based on knowledge. See [Can the agent take containment actions on its own?](/docs/dojo-ai/agents/soc-analyst-agent/#can-the-agent-take-containment-actions-on-its-own) in the SOC Analyst Agent documentation.
* **Scoped to the agent**. Knowledge belongs to the agent you add it to, and only that agent can use it. For example, if your organization has a custom Root Cause Agent for the payments service and another for the platform service, knowledge added to one is not available to the other. To use the same information in more than one agent, add it to each agent.
* **Audit logging for knowledge**. A comprehensive record of who added or changed a fact, and when, is not yet available. Planned for a later phase.

## Example knowledge sources

The following examples show the kind of knowledge you can add for each category.

### Your environment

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

### Operational workflows

The procedures and standards your team follows when it investigates and resolves incidents.

:::note
Existing runbooks work here as they are. The impossible-travel runbook below is also shown as a skill, so you can compare the two. If you want the agent to follow a procedure in a consistent order and answer format, see [Turn a runbook into a skill](/docs/dojo-ai/configure-agents/skills#turn-a-runbook-into-a-skill).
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
| Change correlation | `cart-service` deploys go through Argo CD. Treat any deploy or config change within 60 minutes of a latency alert as the leading hypothesis, and pull the diff from Argo CD. |
| Crash loop sizing | For a pod in `CrashLoopBackOff`, a last termination reason of `OOMKilled` means the memory limit is too low. Size the new limit from the 7-day p95 memory usage. |
| Route-level latency | `cart-service` traces record the HTTP route in the `http.route` attribute. When latency is high, break it down by `http.route` to see whether one endpoint or all of them are slow. |
| Rollback criteria | If a feature-flagged release pushes error rate above 2% for 5 minutes, recommend disabling the flag in LaunchDarkly first and confirm recovery before considering a redeploy. Notify the flag owner in the Slack channel #releases. |
| Escalation path | If an RCA points to a third party such as Cloudflare or Twilio, open a ticket in Jira project `VENDOR-INCIDENT`, link the vendor status page, and page the on-call incident commander. Do not page the internal service team. |

### Historical learning and team judgment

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

## FAQ

### Can I use the same knowledge in more than one agent?

Knowledge is scoped to the agent you add it to, so only that agent can use it. To use the same information in more than one agent, add it to each agent.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/). The agent that knowledge extends.

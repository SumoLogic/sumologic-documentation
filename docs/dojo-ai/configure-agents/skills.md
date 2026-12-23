---
id: skills
title: Agent Skills
sidebar_label: Skills
description: Skills package a procedure your team repeats so a Dojo AI agent follows your approach. Learn how to add a skill and copy security and observability examples.
keywords:
  - agent skills
  - Dojo Studio
  - Dojo AI
  - runbook
  - skills examples
---

import useBaseUrl from '@docusaurus/useBaseUrl';

A skill packages a procedure your team repeats, so the agent follows your approach whenever it is relevant instead of working out the steps on its own.

Without a skill, the agent decides for itself which checks to run first and how to present the result, so two investigations of the same kind can take different routes. A skill tells the agent which route your team prefers.

Skills are read as context when the agent runs. They do not change the underlying model, and your data is not used to adjust it.

Skills add value in three ways:

* **Consistency**. The agent is guided to start with the same first check and to answer in the same shape, so analysts and on-call engineers know where to look. The agent still uses judgment, so results will not be identical on every run.
* **Scope**. A skill is used when it is relevant to the investigation. A 10-step procedure for one scenario does not take up room in instructions that apply to every run.
* **Maintainability**. Your team can name, review, and update a procedure in one place.

To compare skills with instructions and knowledge, see the table in [Agent context](/docs/dojo-ai/dojo-studio#agent-context). A useful test: knowledge is what the agent looks up, and a skill is what the agent carries out. Skills can point to knowledge, so the facts stay in one place. For example, a skill can say "compare the ASN to the approved VPN ranges in knowledge" without copying the ranges.

## View and add skills

The **Skills** page lists the skills available to the agent, along with each skill's origin, scope, and last update.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/skills.png')} alt="Skills page listing the Sumo Logic Core skill managed by Sumo Logic" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic Core**. Managed by Sumo Logic and available to all agents. It covers capabilities every agent draws on for security and observability work. Sumo Logic maintains and expands it over time. You cannot edit it.
* **Custom skills**. Skills you write yourself. Click **Add Skill**, then enter a name, a short description, and what the skill does.

## Who can manage skills

:::info Required permissions
Adding, changing, or deleting a skill requires the Administrator role or Manage access to the agent. This is the same access you need to edit the agent's other settings. For the SOC Analyst Agent, the Manage SOC Analyst Settings (`cseManageSocAnalystSettings`) role capability also works.
:::

## Skill limits

* **Length**. A skill can be up to 12,000 characters.
* **Scoped to the agent**. A skill belongs to the agent you add it to, and only that agent can use it. To use the same skill in more than one agent, add it to each agent. The Sumo Logic Core skill is the exception, because it is available to all agents.
* **Number of skills**. Each agent can have up to 50 skills.

## What skills do not do

A skill tells the agent what to do, not what it is allowed to do. It is guidance the agent reads, not a rule the system enforces, so the agent may adapt the steps to what it finds. A skill also cannot give the agent access it does not already have: a step that needs a tool still depends on the integration being connected and the tool being permitted, and the agent still runs within its owner's permissions. For hard limits such as "never change a flag," rely on those settings, not skill text.

## Example skills

Each example shows the three fields you enter in **Add Skill**.

### Security examples

**Impossible-travel review (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Impossible travel review |
| **Short description** | Decide whether an impossible-travel Insight is a compromised account or expected VPN behavior. |
| **What the skill does** | 1. Pull the user's last five Okta sign-ins and record the ASN for each, not just the geolocation.<br/>2. Compare each ASN to the approved corporate VPN ranges in knowledge. If all match, conclude "expected" and stop.<br/>3. Otherwise, check whether MFA was satisfied, whether a new device appeared, and whether privileged actions followed within an hour.<br/>4. Report the verdict (expected, suspicious, or compromised), the two strongest pieces of evidence, and one next step. If the verdict is suspicious or compromised, open a ticket in Jira project `SEC-INCIDENT` and page the on-call lead. |

**Value added**. The skill guides the agent to check the ASN first, so a login that geolocates to Singapore but comes from your VPN exit node is quickly recognized as expected.

**Same runbook as knowledge**. The same runbook, added as knowledge, is under [Operational workflows](/docs/dojo-ai/configure-agents/knowledge#operational-workflows). As knowledge, the agent looks it up and cites it. As a skill, the agent follows it in the same order and answer format each time.

**Phishing triage (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Phishing triage |
| **Short description** | Size the blast radius of a suspected phishing email. |
| **What the skill does** | 1. Extract the sender, reply-to, subject, and any URLs or attachment hashes.<br/>2. Check URLs and hashes against available reputation sources. If none are connected, say so.<br/>3. Find every other recipient of the same message.<br/>4. Check proxy and DNS logs for clicks from those recipients.<br/>5. Report the verdict, the number of recipients and clicks, and the accounts to review first. |

**Value added**. "Is this email bad?" is rarely the question that sets severity. "Who else got it, and who clicked?" is. The skill steers the agent to answer that second question in every investigation.

### Observability examples

**Post-deploy regression check (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Post-deploy regression check |
| **Short description** | Find out whether a latency or error alert was caused by a recent change. |
| **What the skill does** | 1. Compare the alert start time to the last deploy and the last feature flag change.<br/>2. If either falls within the change correlation window set in knowledge, treat it as the leading hypothesis and pull the diff.<br/>3. If neither does, break the metric down by route to see whether one endpoint or all of them are affected.<br/>4. Open the slowest traces and name the span that accounts for most of the time.<br/>5. Report the likely cause, your confidence, and what you could not check. |

**Value added**. Changes are a common cause of incidents, so the skill directs the agent to check them first. The investigation starts with the most likely cause.

**Crash loop diagnosis (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Crash loop diagnosis |
| **Short description** | Explain why a pod is restarting and recommend a fix. |
| **What the skill does** | 1. Read the last termination reason first.<br/>2. If it is `OOMKilled`, compare the memory limit to 7-day p95 usage and recommend a new limit.<br/>3. If it is a non-zero exit code, read the last 100 log lines from the previous container and look for config or startup errors.<br/>4. Check whether the restarts fall inside a known change window in knowledge before calling them abnormal.<br/>5. Report the cause and one recommended action. |

**Value added**. The skill guides the agent to start from the termination reason, which separates a sizing problem from a bad config, so the answer ends with a concrete recommendation.

## Turn a runbook into a skill

Consider a skill when:

* **You want a consistent route**. The same first check and the same answer shape on a recurring kind of investigation.
* **The runbook mixes facts and steps**. Put the steps in the skill and the facts in knowledge.
* **The runbook is written for a person**. Background, screenshots, and history help a reader but add length for the agent. A skill is a short version of the steps.

Keep it as [knowledge](/docs/dojo-ai/configure-agents/knowledge) when it is mostly reference, such as queries, names, and thresholds, or when you want the agent to cite it in its results.

## Write effective skills

* **One procedure per skill**. "Impossible travel review" works. "Identity investigations" does not.
* **Name the task, not the team**. The name should say when the skill applies.
* **Say what should change the agent's next step**. For example, "If the ASN matches, conclude 'expected' and stop" is more useful than "check the ASN."
* **Define the output**. Say what the answer should lead with and what it should include.
* **Reference knowledge instead of copying it**. Facts that change belong in knowledge, so you update them once.

## FAQ

### Who can add, edit, or delete a skill?

Users with the Administrator role or Manage access to the agent. See [Who can manage skills](/docs/dojo-ai/configure-agents/skills#who-can-manage-skills).

### What are the limits for skills?

A skill can be up to 12,000 characters, and skills belong to a single agent. See [Skill limits](/docs/dojo-ai/configure-agents/skills#skill-limits).

### What is the difference between knowledge and skills?

Knowledge is what the agent looks up, such as facts, patterns, and runbooks, and the agent cites the entries it uses. A skill is a procedure the agent carries out, and the agent uses it when it is relevant to the investigation. Skills can point to knowledge, so facts such as VPN ranges stay in one place.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Knowledge](/docs/dojo-ai/configure-agents/knowledge). Give the agent facts to look up.

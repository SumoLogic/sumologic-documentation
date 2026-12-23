---
id: custom-agents
title: Custom Agents in Dojo Studio
sidebar_label: Custom agents
description: Create custom agents in Dojo Studio for your team, learn when to build one, who can create one, and how teams use them for observability and security.
keywords:
  - custom agents
  - Dojo Studio
  - Dojo AI
  - create agent
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Custom agents are agents you build for your own team's work, alongside the Sumo Logic-provided SOC Analyst Agent and Root Cause Agent. For example, you might create an agent that triages alerts for one service or follows your team's escalation process. You can start from scratch or from an existing template. To decide whether you need one, see [When to create a custom agent](/docs/dojo-ai/configure-agents/custom-agents#when-to-create-a-custom-agent). For example scenarios, see [Examples of custom agents](/docs/dojo-ai/configure-agents/custom-agents#examples-of-custom-agents).

:::info
Custom agents are in public preview.
:::

Like the Sumo Logic-provided agents, a custom agent has its own instructions, knowledge, memories, skills, integrations, tasks, permissions, and sharing settings. Unlike them, you can also edit its name, description, and avatar.

## When to create a custom agent

Create a custom agent when a team, business unit, or customer environment needs an agent dedicated to its own domain and access boundaries.

If you only want an existing agent to handle additional workloads, such as monitoring more alerts or posting to another channel, update that agent's [tasks](/docs/dojo-ai/configure-agents/tasks) or [integrations](/docs/dojo-ai/configure-agents/integrations) instead.

A custom agent is a good fit when:

* **Your team owns a specific domain**. When a team manages distinct services or customer environments with dedicated runbooks, escalation paths, and triage criteria, a custom agent works from those rules rather than generic defaults.
* **Your team needs independent control**. A team can update its agent's instructions, knowledge, skills, and integrations as practices evolve, without coordinating changes with other teams that share a Sumo Logic-provided agent.
* **Investigations benefit from focused memory**. Agents automatically retain memories from past runs. Keeping runs scoped to one domain keeps learned patterns relevant to that team's systems instead of mixing them with unrelated workloads.
* **You need isolated data and tool access**. Separate customers, regions, or business units often need strict boundaries around what an agent knows and can access. Each custom agent has its own knowledge, memories, and integrations, and runs automated investigations with its owner's Sumo Logic role permissions. For how permissions work in interactive chats, see [Permissions](/docs/dojo-ai/configure-agents/access#permissions).

## Roles and permissions

By default, everyone in your org can create custom agents. To control who can create them, an administrator can turn on the **Dojo AI role-based access** setting in **Administration** > **Account** > **Feature Management**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/feature-management.png')} alt="Feature Management page with the Dojo AI role-based access feature enabled" style={{border: '1px solid gray'}} width="800" />

The setting is a toggle with two states:

* **Off (default)**. Everyone in your org can create agents.
* **On**. Only users with a specific capability can create a custom agent.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/administer-dojo-ai-role.png')} alt="Create New Role panel with the Administer Dojo AI capability selected under Dojo AI" style={{border: '1px solid gray'}} width="548" />

  :::info Required permissions
  You need the **Administer Dojo AI** capability to create a custom agent. You can find it under **Users and Roles** > **DojoAI**.
  :::

## Create a custom agent

1. Go to **Dojo AI** > **Studio** > **Create Agent**.
1. Add a name, description, and avatar image. Optionally, start from an existing template.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/create-agent.png')} alt="Create Agent dialog with Name, Description, optional Template, and Avatar fields and the Create button" style={{border: '1px solid gray'}} width="500" />
1. Click **Create**.

After you create the agent, set up its context and access and add a task. See [How an agent works](/docs/dojo-ai/dojo-studio#how-an-agent-works).

## Use a custom agent

To talk to a custom agent, open Mobot, then select the agent from the dropdown menu. The menu lists the agents you have access to, including custom agents. Learn more in [Mobot](/docs/dojo-ai/mobot).

## Examples of custom agents

The following scenarios show how teams use custom agents for observability and security.

**Observability: service-owning teams**

* **Checkout team**. Most checkout incidents trace back to feature flag changes. A custom agent configured with the Checkout team's dependency map and Slack integration checks recent flag changes first, drafts a post in the team's channel, and recommends paging the Checkout on-call.
* **Platform team**. The Platform team manages shared Kubernetes clusters. Its agent references the team's runbooks in knowledge to check shared dependencies, such as DNS and the service mesh, before investigating individual services.

**Security: customer, region, or business unit isolation**

* **Managed Security Service Provider (MSSP)**. You manage several customers from a single org. Each customer has unique scanners, maintenance windows, and alert exceptions. A dedicated agent per customer makes investigations reflect that customer's environment and approved exceptions.
* **Multi-SOC enterprise**. Regional Security Operations Centers (SOCs) use different on-call rotations, ticketing tools, and local exceptions. Each SOC manages its own agent, with localized integrations and sharing permissions, tuned to regional workflows.

## FAQ

### What is the difference between a Sumo Logic-provided agent and a custom agent?

Sumo Logic provides the SOC Analyst Agent and the Root Cause Agent, which you can configure but not rename or restyle. A custom agent is one you build for your team, and you can also edit its name, description, and avatar. See [Types of agents](/docs/dojo-ai/dojo-studio#types-of-agents).

### How do I create a custom agent?

Go to **Dojo AI** > **Studio** > **Create Agent**. See [Create a custom agent](/docs/dojo-ai/configure-agents/custom-agents#create-a-custom-agent).

### Who can create custom agents?

By default, everyone in your org can. An administrator can limit it to users with the **Administer Dojo AI** capability. See [Roles and permissions](/docs/dojo-ai/configure-agents/custom-agents#roles-and-permissions).

### How do I talk to a custom agent?

Open Mobot anywhere in the Sumo Logic UI and select the custom agent from the dropdown menu. You see agents you own or that have been [shared](/docs/dojo-ai/configure-agents/access#sharing) with you.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Mobot](/docs/dojo-ai/mobot). Talk to your custom agents.

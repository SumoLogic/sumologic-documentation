---
id: access
title: Agent Access
sidebar_label: Access
description: See the roles a Dojo AI agent works with, how it inherits access from its owner, and how to share it with users or roles using Manage and Use access.
keywords:
  - agent access
  - agent permissions
  - agent sharing
  - Dojo Studio
  - change owner
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Access decides who can use or manage a Dojo AI agent, and what the agent can reach. In Dojo Studio, the **Permissions** and **Sharing** pages cover the agent's roles, its owner, and who can use or manage it. To control what an agent can connect to, see [Integrations](/docs/dojo-ai/configure-agents/integrations).

## Permissions

The **Permissions** page shows the roles an agent works with in Sumo Logic and the permissions those roles grant. To control who can use or manage an agent, see [Sharing](/docs/dojo-ai/configure-agents/access#sharing).

<img src={useBaseUrl('img/dojo-ai/dojo-studio/permissions.png')} alt="Permissions page for the Root Cause Agent showing the owner, the Change Ownership button, and a table of roles and permissions" style={{border: '1px solid gray'}} width="800" />

An agent never has more access than the person it acts for:

* **Scheduled and triggered runs**. These use the owner's permissions, so they can never see or do more than the owner can.
* **Chat**. In a Mobot conversation, the agent uses the permissions of the person chatting.
* **Visibility of results**. Anyone who can see an alert or Insight can see the agent's investigation and trace for it, including the context the agent used. They cannot interact with the agent unless it is shared with them.

Each agent has exactly one owner. The owner is the only person who can connect [integrations](/docs/dojo-ai/configure-agents/integrations). Users with the Administrator role can manage all agents by default.

By default, the SOC Analyst Agent and Root Cause Agent run with system-wide access. To control what an agent can access, assign an owner. The agent then inherits the owner's permissions when it investigates an alert or Insight.

### Change the owner

Anyone with Manage access to the agent or the Administrator role can claim ownership. To change the owner of an agent, click **Permissions** > **Change Ownership**.

:::note
Before you claim ownership, make sure you have all the access the agent needs to perform investigations, because the agent runs with your permissions.
:::

<img src={useBaseUrl('img/dojo-ai/dojo-studio/change-ownership.png')} alt="Change Ownership dialog showing the current owner, the new owner, and a warning that the agent's integrations are disconnected" style={{border: '1px solid gray'}} width="800" />

## Sharing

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

To change someone's access, select a different level in the **Access** column of the **See who has access** list in the Share dialog. To remove a user's or role's access, click **Sharing** > **Share**, then remove them from the **See who has access** list. To transfer ownership of the agent, click **Change Ownership** next to the owner. Learn more in [Permissions](/docs/dojo-ai/configure-agents/access#change-the-owner).

## FAQ

### Can an agent access more than I can?

No. An agent never has more access than the person it acts for. Scheduled and triggered runs use the owner's permissions, and chat in Mobot uses the permissions of the person chatting.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Integrations](/docs/dojo-ai/configure-agents/integrations). Connect an agent to third-party systems.

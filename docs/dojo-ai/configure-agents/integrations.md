---
id: integrations
title: Agent Integrations
sidebar_label: Integrations
description: Connect a Dojo AI agent to third-party systems through API and MCP integrations, set tool permissions, and learn who can connect integrations for an agent.
keywords:
  - agent integrations
  - Dojo Studio
  - Dojo AI
  - MCP integrations
---

:::info
This feature is in Public Preview. It is available to all customers, but it may not behave as described in every case.
:::

Integrations connect an agent to third-party systems, so the agent can access data and tools outside Sumo Logic. The **Integrations** page lists all the installed integrations available in the App Catalog, including both API and MCP integrations. Integrations are set per agent, so connect them separately for each agent that needs them.

:::info Required permissions
Only the agent's owner can connect integrations. Other users with manage access can edit the agent's other settings but cannot add integrations. To connect an integration when you are not the owner, [change ownership](/docs/dojo-ai/configure-agents/access#change-the-owner) first. Changing ownership disconnects the agent's existing integrations.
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

## FAQ

### Who can connect integrations for an agent, and whose resources does the agent use?

Only the agent's owner can add and connect integrations. The resources the owner provides are used only when the agent runs ambiently (on its own, without a user in the conversation).

When users talk to the agent through Mobot, the agent does not use the owner's resources. It acts with the permissions of the person in the conversation. Sharing an agent never gives other users access to the owner's connected accounts.

### How do tool permissions work?

You can set a permission for each tool in an integration:

* **Always allow**. The agent uses the tool during ambient runs with no human approval.
* **Ask for approval**. The agent pauses and waits for a person to approve before it uses the tool.
* **Deny**. The agent cannot use the tool.

These settings apply only to ambient runs. In Mobot conversations, a human always approves actions, whatever the tool's setting.

### How will I know if an integration connection fails?

If credentials expire, a connection drops, or an integration fails for any other reason, the agent does not show an alert. Sumo Logic is adding these failures to the audit logs so you can find them. To search the audit logs, use `_index=sumologic_audit_events`. Until the failures are logged, check your integration connections from time to time, especially for agents that run ambiently.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Permissions](/docs/dojo-ai/configure-agents/access#permissions). Change the owner of an agent.

---
title: Outbound Integrations
sidebar_label: Outbound Integrations
description: Learn how outbound integrations let Sumo Logic and DojoAI agents send requests to third-party systems through APIs and MCP servers.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Outbound integrations connect Sumo Logic and DojoAI agents to third-party systems through APIs and MCP servers. You can use them across playbook automation workflows and with DojoAI agents. For an overview of inbound and outbound integrations, see [Integrations](/docs/integrations/integrations-overview/).

Outbound integrations are delivered in two ways:

- [Integrations via API](/docs/integrations/outbound/integrations-via-api/). Connect a service through its API. Each integration offers a fixed set of actions for use in playbooks.
- [Integrations via MCP](/docs/integrations/outbound/integrations-via-mcp-server/). Connect a tool through an MCP server. The server automatically makes the tools available for use with agents in DojoAI Studio.

By default, the **Outbound Integrations** tab lists every integration, both those provided in the catalog and the custom integrations you added.

## Prerequisites

Ensure you have the following permissions enabled:
- The **Manage Integrations** permission to add a server or connection, make a connection the default, disconnect, delete, set up an integration resource, and control who can use a connection. It also lets you view and install integrations.
- The **View Integrations** permission lets you view integrations and connect your own account (per-user OAuth).<br/><img src={useBaseUrl('img/integrations/integrations-permissions.png')} alt="integrations-tab" style={{border: '1px solid gray'}} width="300" />
- MCP servers need to be enabled for your organization.
- An account at the vendor that can create the credentials you need, such as a token, an API key, or an OAuth app.

## Anatomy of an outbound integration card

Each card shows one integration. Select a card to open the integration. From there, you can connect it, view its actions or tools, and manage its connections.

| | Integrations via API | Integrations via MCP |
|:--|:--|:--|
| | <img src={useBaseUrl('img/integrations/outbound-integrations-card-anatomy.png')} alt="Outbound integrations card anatomy" width="800" /> | <img src={useBaseUrl('img/integrations/outbound-mcp-integration-card-anatomy.png')} alt="MCP integration card" width="900" /> |
| Logo and name | The vendor logo and name. | The vendor logo and name. |
| Description | A summary of what the API integrations do. | A summary of what the integrations via MCP do. |
| Integration type | - The **API** label on the integration card indicates integrations built and maintained by Sumo Logic for a specific vendor API. Each one offers a fixed set of actions for use in playbooks.<br/>- Custom integrations are denoted by a settings icon.<br/><img src={useBaseUrl('img/integrations/custom-api-integration.png')} alt="custom API integration" width="500" /> | - The **MCP** label on the integration card indicates integrations that connect to a server published by the vendor using MCP. The server's tools become available automatically.<br/>- Custom integrations are denoted by a settings icon.<br/><img src={useBaseUrl('img/integrations/custom-mcp-integration.png')} alt="custom MCP integration" width="600" /> |
| Status | - **Installed**. An installation is configured. Cards with no badge are not installed.<br/>- **Upgrade Available**. If a newer version of a connected API integration is available, an Upgrade Available label appears in the top-right corner of the card.<br/>- A card with a blank status label indicates that no integration has been installed. | - **Connected**. A connection is configured.<br/>- **Not connected**. Integrations in the catalog that you have not connected yet.<br/>- A card with a blank status label indicates that no connection has been configured. |
| Operations | **Actions**. The number of actions an API integration provides. You add actions to playbooks. | **Tools**. The number of tools an MCP server provides per connection. DojoAI agents use tools. |

### Actions

The **Actions** label indicates how many actions an API integration provides. You add actions to playbooks.

Follow the steps below to view the Actions details:
1. Navigate to the **Integrations** tab in App Catalog and select **Outbound Integrations**.
1. Select an API integration card.
1. Click the **What's Included** tab.
<img src={useBaseUrl('img/integrations/api-integrations-actions.png')} alt="API integrations actions" width="700" />

### Tools

The **Tools** label indicates the number of tools an MCP server provides per connection. DojoAI agents use tools.

Follow the steps below to view the Tools details:
1. Navigate to the **Integrations** tab in App Catalog and select **Outbound Integrations**.
1. Select an MCP integration card.
1. Navigate to the **Connections** tab and select any row that displays one or more values in the **Tools** column.
<img src={useBaseUrl('img/integrations/mcp-integrations-tools.png')} alt="MCP integrations tools" width="700" />

## Add a custom integration

If the catalog does not include the tool you need, use the **+ Add Custom** dropdown in the top-right corner of the **Outbound Integrations** tab to create a custom integration.

1. In App Catalog, open the **Integrations** tab and select **Outbound Integrations**.
1. Click **+ Add Custom**.
1. Select **MCP Server** or **API Integration** from the dropdown.
1. Complete the setup that opens for the type you chose.
    - **MCP Server**. Connect your own MCP server as an integration. [Learn more](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/).
    - **API Integration**. Connect a service through its API. You will be redirected to the [Integrations](/docs/platform-services/automation-service/automation-service-integrations/#create-a-new-integration) page, where you can create a custom integration.

## Related topics

- [Installing and Upgrading Automation Integrations](/docs/integrations/outbound/integrations-via-api/install-automation-integrations/)
- [Configure Authentication for Automation Integrations](/docs/integrations/outbound/integrations-via-api/configure-authentication/)
- [Automation Service Integrations](/docs/platform-services/automation-service/automation-service-integrations/)

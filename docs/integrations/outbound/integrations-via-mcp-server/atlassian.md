---
id: atlassian
title: Atlassian
sidebar_label: Atlassian
description: Learn how to connect the Atlassian MCP server to Sumo Logic so that DojoAI agents can use Atlassian tools.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This page covers how to connect the Atlassian MCP server to Sumo Logic. For the general setup steps, see [Set up an integration via MCP](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/).

:::info
Use the **v2** address `https://mcp.atlassian.com/v2/mcp`. Atlassian is retiring the older v1 address, and v2 uses a different set of permissions (scopes) from the older Jira and Confluence ones.
:::

## Prerequisites

Before you start, make sure you have:
- An Atlassian account with access to the Jira or Confluence site you want to use.
- The **Manage Integrations** permission, to add a server or connection.
- The redirect URL for your Sumo Logic deployment, from the [redirect URL table](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls).
- An Atlassian organization admin, for Auto-register (to allow the Sumo Logic domain once) and for Basic auth (to enable API token sign in).
- Access to the [Atlassian developer console](https://id.atlassian.com/login?continue=https%3A%2F%2Fdeveloper.atlassian.com%2Fconsole%2Fmyapps%2F), if you use your own OAuth credentials.

## Authentication method

Auto-register is the method Atlassian's MCP server is built around, so use it unless you need your own OAuth app or a shared identity.

| Method | Who is signed in | What you set up on Atlassian |
|:--|:--|:--|
| OAuth 2.0 (Authorization code) - Auto-register (Dynamic Client Registration) | Each user, with their own Atlassian account. | No app, client ID or secret to create. An Atlassian organization admin must allow the Sumo Logic domain once. |
| OAuth 2.0 (Authorization code) - Use your own credentials | Each user, with their own Atlassian account. | Create an OAuth 2.0 (3LO) app in the Atlassian developer console. |
| Basic auth | One shared identity. | Create an API token for a user, or ask your Atlassian admin to enable token access. |

## Vendor configuration

### Configure Atlassian settings for Sumo Logic sign-in

Sumo Logic registers an OAuth app with Atlassian for you and no credentials are needed for this process. Atlassian only completes the sign in from domains your organization allows, so an admin must do the following step only once.

1. Sign in to the [Atlassian Administration](https://id.atlassian.com/login?continue=https%3A%2F%2Fadmin.atlassian.com%2F%3Fare%3Daid) platform and navigate to **Rovo > Atlassian MCP server > Domain settings**.
1. Add either the host of your Sumo Logic deployment with a wildcard path, for example `https://service.us2.sumologic.com/**`, or the full redirect URL for your deployment. Use the host or URL from the [redirect URL table](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls). Without this, sign in fails with **The redirect URI is not allowed** message.

{/* TO CONFIRM: the full admin menu path for Atlassian MCP server domain settings, and which formats Atlassian accepts (host with wildcard path, or full redirect URL). */}

### Client ID and secret

1. Sign in to the [Atlassian developer console](https://id.atlassian.com/login?continue=https%3A%2F%2Fdeveloper.atlassian.com%2Fconsole%2Fmyapps%2F) platform and select **Create > OAuth 2.0 integration**.
1. Enter a name and agree to the terms.
1. Navigate to **Authorization** and select **Configure** next to OAuth 2.0 (3LO) to add the following configurations:
    - **Callback URL**. Enter the [redirect URL](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls) for your Sumo Logic deployment, copied exactly from the [redirect URL table](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls). It must match exactly.
    - **Permissions**. Add the [scopes](#scope) the MCP tools need.
    - **Distribution**. Select **Sharing** if people outside your own Atlassian organization will connect. Atlassian then asks for a vendor name, a privacy policy URL and a terms of service URL.
1. Open **Settings** in the app and copy the **Client ID** and the **Secret**.

### API token

:::info
Token sign in must be enabled by your Atlassian organization admin before it works.
:::

1. On Atlassian, create a personal API token and select **Atlassian MCP V2** under the **Select API Token App** option to apply the required scopes.
1. Note the email of the account that owns the token.

#### Scope

Atlassian's MCP server v2 uses its own scopes, named like `read:jira:agent-interface`. Add the ones for the tools you want:

| To allow | Scope |
|:--|:--|
| Read Jira | `read:jira:agent-interface` |
| Create and change Jira work items | `write:jira:agent-interface` |
| Search Jira | `search:jira:agent-interface` |
| Read Confluence | `read:confluence:agent-interface` |
| Create and change Confluence pages | `write:confluence:agent-interface` |
| Search Confluence | `search:confluence:agent-interface` |
| Identify the user (required) | `read:me` |
| Stay connected without signing in again (recommended) | `offline_access` |

Deleting and managing Jira projects needs further scopes, which an Atlassian admin must enable.

## Connection setup in Sumo Logic

### Option 1: OAuth 2.0 (Authorization code) - Auto-register (Dynamic Client Registration)

Sumo Logic registers an OAuth app with Atlassian for you and no credentials are needed for this process. Atlassian only completes the sign in from domains your organization allows, so an admin must do the [vendor step](#configure-atlassian-settings-for-sumo-logic-sign-in) once.

Follow the steps below to configure the connection:
1. [**New UI**](/docs/get-started/sumo-logic-ui). To access the integrations, in the main Sumo Logic menu select **App Catalog > Integrations > Outbound Integrations**.
1. Click the **Atlassian** card.
1. Click **Connect** to open the **Connect Atlassian MCP** configuration panel.
1. Enter the connection name.
1. Under **Authentication configuration**, select **OAuth 2.0 (Authorization code)**.
1. Under **Authorization**, select **Auto-register (Dynamic Client Registration)**. The server automatically registers an OAuth app. No credentials needed.
1. Click **Connect**.
1. On the Atlassian approval screen, check the site under **Install app on**, and then select **Accept**.

The connection works only for the site chosen here. To use more than one Atlassian site, connect again and choose the other site.

:::note
You do not enter a redirect URL in an Atlassian app for this method. Sumo Logic sends the URL for your deployment when it registers, and the admin only allows its domain.
:::

### Option 2: OAuth 2.0 (Authorization code) - Use your own credentials

1. [**New UI**](/docs/get-started/sumo-logic-ui). To access the integrations, in the main Sumo Logic menu select **App Catalog > Integrations > Outbound Integrations**.
1. Click the **Atlassian** card.
1. Click **Connect** to open the **Connect Atlassian MCP** configuration panel.
1. Enter the connection name.
1. Under **Authentication configuration**, select **OAuth 2.0 (Authorization code)**.
1. Under **Authorization**, select **Use your own credentials**.
1. Add the Client ID and Client Secret collected from the [Atlassian platform](#client-id-and-secret).
1. (Optional) **Public Client**. When enabled, Sumo Logic does not require a client secret, and PKCE is mandatory.
1. Add the scopes, separated by spaces, including `offline_access`.
1. Click **Connect**.
1. On the Atlassian approval screen, check the site under **Install app on**, and then select **Accept**.

The connection works only for the site chosen here. To use more than one Atlassian site, connect again and choose the other site.

### Option 3: Basic auth (API token)

1. [**New UI**](/docs/get-started/sumo-logic-ui). To access the integrations, in the main Sumo Logic menu select **App Catalog > Integrations > Outbound Integrations**.
1. Click the **Atlassian** card.
1. Click **Connect** to open the **Connect Atlassian MCP** configuration panel.
1. Enter the connection name.
1. Under **Authentication configuration**, select **Basic Auth**.
1. Enter the username or account's email collected from [Atlassian platform](#api-token).
1. Enter the password or API token collected from [Atlassian platform](#api-token).
1. Click **Connect**.

#### Limitations

- Everyone who is allowed to use the connection acts as that account.
- Some tools are not available with API tokens, so the tool list can be shorter than with OAuth.
- The token is not tied to one Atlassian site, so tool calls must name the site.
- Tokens expire. Replace them before then by adding a new connection and deleting the old one.

## Troubleshoot

| Symptom | What to check |
|:--|:--|
| Sign in works but tool calls fail or ask you to connect again. | Check the app has the agent-interface scopes, not only the older Jira and Confluence ones. Then disconnect and connect again, so you approve the new scopes. |
| A tool says access to a site is not granted | The connection is tied to the site chosen on the approval screen. The tool is asking for a different site. Connect again and choose that site. |
| You are asked to connect again after about an hour | Add offline_access to the scopes, so Atlassian issues a refresh token. |
| Auto-register fails with "The redirect URI is not allowed" or "Your admin has blocked this domain" | An Atlassian organization admin has not allowed the Sumo Logic domain yet. Add it under Domain settings of the Rovo MCP server (Option 1), then connect again. If it still fails, delete the entry and add it again. |
| Atlassian rejects the callback URL | The Callback URL on the app must match your deployment's URL exactly. |
| The tool list is shorter than expected | The sign in method or scopes do not include those tools. API tokens give fewer tools than OAuth. |

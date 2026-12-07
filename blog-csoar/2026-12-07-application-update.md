---
title: December 7, 2026 - Application Update
hide_table_of_contents: true
image: https://assets-www.sumologic.com/company-logos/_800x418_crop_center-center_82_none/SumoLogic_Preview_600x600.jpg?mtime=1617040082
keywords:
  - automation service
  - cloud soar
  - app catalog
  - mcp
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## November release

The following updates were made in November 2026.

### Platform

#### App Catalog integration management

As part of unifying integration management within the App Catalog, we have also introduced the following updates:

* **Unified installation**. Discover and install integrations and playbooks from the App Catalog instead of App Central. [Learn more](/docs/integrations/).
* **Model Context Protocol (MCP) integrations**. Use MCP integrations with Dojo agents. Existing API integrations continue to power playbooks and can also be used by Dojo agents. [Learn more](/docs/integrations/outbound/integrations-via-mcp-server/).
* **Enhanced search and filtering**. Find integrations faster with multi-select filtering by integration type, connection status, and certification level.
* **In-catalog resource configuration and testing**. Configure, edit, and test API integration resources in the App Catalog without leaving the page. [Learn more](/docs/integrations/outbound/integrations-via-api/install-automation-integrations/).
* **Connection access management**. Control which roles and users can run tools through a specific integration connection when using Dojo agents. [Learn more](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/).

### Integrations

For details on Automation Service Integrations updates, see [Automation Service Integrations](/release-notes-service/2026/11/30/apps/#automation-service-integrations-enhancements).

### Bug Fixes

#### Playbooks

Fixed an issue where Playbooks agent tool execution did not fully enforce access key scopes and role permissions. Agent tool execution now enforces both across all playbook interactions.

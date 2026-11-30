---
title: Integrations via API
sidebar_label: Integrations via API
sidebar_position: 1
description: Learn about the Sumo Logic integrations that connect Sumo Logic and DojoAI agents to other tools and services through their APIs.
---

import DocCardList from '@theme/DocCardList';
import {useCurrentSidebarCategory} from '@docusaurus/theme-common';
import useBaseUrl from '@docusaurus/useBaseUrl';

API integrations connect Sumo Logic to other tools and services through their APIs. Each integration offers a fixed set of actions that you add to playbooks. You can use them across playbook automation workflows and with DojoAI agents.

## Prerequisites

Ensure you have the **Manage Integrations** and **View Integrations** permissions to view and install integrations.<br/><img src={useBaseUrl('img/integrations/integrations-permissions.png')} alt="integrations-tab" style={{border: '1px solid gray'}} width="300" />

To get started, see:

- [Installing and Upgrading Automation Integrations](/docs/integrations/outbound/integrations-via-api/install-automation-integrations/). Install an integration from the catalog and keep it up to date.
- [Configure Authentication for Automation Integrations](/docs/integrations/outbound/integrations-via-api/configure-authentication/). Set up the connection an integration uses to sign in to the service.

If the service you need is not in the catalog, add a custom API integration. In App Catalog, open the **Integrations** tab, select **Outbound Integrations**, click **+ Add Custom**, and select **API Integration**. To learn more, see [Outbound Integrations](/docs/integrations/outbound/#add-a-custom-integration).

<DocCardList items={useCurrentSidebarCategory().items} />

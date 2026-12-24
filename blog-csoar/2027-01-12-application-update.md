---
title: January 12, 2027 - Application Update
hide_table_of_contents: true
image: https://assets-www.sumologic.com/company-logos/_800x418_crop_center-center_82_none/SumoLogic_Preview_600x600.jpg?mtime=1617040082
keywords:
  - automation service
  - cloud soar
  - playbooks
  - wait node
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## December release

The following updates were made in December 2026.

### Playbooks

#### Wait node

You can now add a wait node to a playbook to pause execution for a set amount of time. Configure a duration in seconds or minutes, up to a maximum of 15 minutes. When the time passes, the playbook resumes automatically from the next node.
* **Give actions time to finish**. Pause a playbook so enrichment, indexing, or containment actions can complete before the next step runs.
* **See the wait in progress**. While a playbook waits, the node shows a countdown of the remaining time, and the execution results show how long the playbook waited.
* **Stop a waiting playbook**. Stopping a playbook while it waits ends it. It does not resume.

For details, see [Add a wait node to a playbook](/docs/platform-services/automation-service/playbooks/create-playbooks/#add-a-wait-node-to-a-playbook).

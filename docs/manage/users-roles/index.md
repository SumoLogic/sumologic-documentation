---
slug: /manage/users-roles
title: Users and Roles
description: Manage Sumo Logic users and roles using role-based access control (RBAC) to assign capabilities, search filters, and data access permissions to users.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/icons/business/user-permissions.png')} alt="User Permissions icon" width="50"/>

These topics have information about creating and managing Sumo Logic roles and users. In Sumo Logic,  an administrator controls access to capabilities and data by assigning capabilities and search filters to roles, and then assigning user to roles. For more information, see [Role-Based Access Control](/docs/manage/users-roles/roles/role-based-access-control/).

[**New UI**](/docs/get-started/sumo-logic-ui/). To access the Users and Roles page, in the main Sumo Logic menu select **Administration**, and then under **Users and Roles** select either **Users** or **Roles**. You can also click the **Go To...** menu at the top of the screen and select **Users** or **Roles**. 
 
[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). To access the Users and Roles page, in the main Sumo Logic menu select **Administration > Users and Roles**. 

:::info Required permissions
To manage users and roles, you must have the Administrator role or your role must have been assigned the [Manage Users and Roles capability](/docs/manage/users-roles/roles/role-capabilities/#user-management).
:::

import DocCardList from '@theme/DocCardList';
import {useCurrentSidebarCategory} from '@docusaurus/theme-common';

In this section, we'll introduce the following concepts:

<div className="box-wrapper">
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/manage/users-roles/roles/role-based-access-control')}><img src={useBaseUrl('img/icons/business/user-permissions.png')} alt="User and gear icon" width="40"/><h4>Manage Roles</h4></a>
  <p>Learn how to use roles to determine the functions that users can perform in Sumo Logic and the data they can view.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/manage/users-roles/roles/create-manage-roles')}><img src={useBaseUrl('img/icons/business/user-permissions.png')} alt="User and gear icon" width="40"/><h4>Manage Users</h4></a>
  <p>Learn how to create user accounts and assign roles to users.</p>
  </div>
</div>
</div>

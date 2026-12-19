---
id: role-based-access-control
title: Role-Based Access Control
description: Role-Based Access Control (RBAC) allows you to grant capabilities and access to data in Sumo Logic using roles.
---



Sumo Logic supports Role-Based Access Control (RBAC) to control access to Sumo Logic functionality and to limit the data that users may view.  

:::info Required permissions
To manage users and roles, you must have the Administrator role or your role must have been assigned the [Manage Users and Roles capability](/docs/manage/users-roles/roles/role-capabilities/#user-management).
:::

With RBAC, you do not assign permissions directly to users. Instead, you assign permissions to roles, and then assign roles to users. Specifically, when you create a role, you assign it a set of capabilities and a role search filter. 

A [capability](/docs/manage/users-roles/roles/role-capabilities/) is the right to perform a particular function in Sumo Logic, for instance “Manage connections”, “View collectors” and “Manage password policy”. 

A [role search filter](/docs/manage/users-roles/roles/construct-search-filter-for-role/) limits what log data a user with that role may view—it’s essentially a log query. Like any other log query, a search filter can use Sumo Logic built-in metadata fields, keywords, and logical operators. You can assign multiple roles to a particular user. When a user has multiple roles, Sumo Logic combines the role filters from each of the roles using OR to come up with the combined role filter. When a Sumo Logic user runs a log query, Sumo Logic silently prepends the user’s query with the user’s combined role filter. Note that when multiple roles filters are applied to a query, the least restrictive filter takes precedence.  

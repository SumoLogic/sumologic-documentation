---
id: windows-active-directory-inventory-source
title: Windows Active Directory Inventory Source
sidebar_label: Windows Active Directory Inventory Source
description: Collect Windows Active Directory inventory data including computer names, usernames, and locations to enrich Cloud SIEM log data and build network profiles.
keywords:
    - windows-active-directory-inventory
    - cloud-SIEM-enterprise
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Our Windows Active Directory Inventory source collects inventory data from [Active Directory Database](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/). This includes information such as computer names, user names, email addresses, and location information.

[Sumo Logic Cloud SIEM](/docs/cse) uses information from Windows Active Directory Inventory to enrich log data to help provide additional context and build a more complete profile of your network, for example, by connecting the dots between a location, and the servers, workstations, and users in that location.

:::note
The Sumo Logic installed collector with the Windows Active Directory Inventory source can be installed on a Domain Controller or a server that is a member of the domain.  

This source is available with collector version 19.351-4 and later.
:::

The following information is collected:

* Username
* Email address
* Departments to which employee belongs
* Employee’s manager
* Security groups to which the employee is assigned, which allows Cloud SIEM to determine the privileges the user has on the company network

## Setup

:::tip
Install a single Active Directory source to collect inventory data from your entire AD domain.
:::

To configure a Windows Active Directory Inventory source:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To..**. menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find the installed collector you'd like to add the Source to. Click **Add** and then choose **Add Source** from the pop-up menu.
1. Click **Windows Active Directory Inventory**.<br/><img src={useBaseUrl('/img/send-data/windows-ad-inventory-source-icon.png')} alt="Windows Active Directory Inventory icon" width="125"/>
1. Set the following:  <br/><img src={useBaseUrl('img/send-data/windows-ad-source-input.png')} alt="Windows Active Directory Inventory Source" style={{border: '1px solid gray'}} width="600" />
   * **Name**. Type the name for the new source. 
   * **Description** is optional.
   * **Fetch Interval**. By default, Active Directory is queried for data every 24 hours (86400 seconds). You can select a more frequent interval, but it should not be more frequent than every 10 hours (36000 seconds).
   * **Source Category**. Enter a string used to tag the output collected from this source with searchable metadata. For example, typing **web_apps** tags all the logs from this Source in the sourceCategory field, so running a search on `_sourceCategory=web_apps` would return logs from this source. For more information, see [Metadata Naming Conventions](/docs/send-data/reference-information/metadata-naming-conventions.md) and our [Best Practices: Good and Bad Source Categories](/docs/send-data/best-practices#good-and-bad-source-categories). You can define a Source Category value using system environment variables, see [Configuring sourceCategory using variables](local-windows-event-log-source.md) below.
   * **Fields**. Click the **+Add Field** link to define the fields you want to associate, each field needs a name (key) and value. You need to set the following fields.
   * `_siemVendor`: Microsoft
   * `_siemProduct`: Windows
   * `_siemForward`: true
   * `_siemDataType`: Inventory
     * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
     * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
   * **Active Directory Attributes**. (Optional)
     * **Additional Attributes**. Provide a semi-colon separated list of the LDAP Names of Active Directory attributes to report, in addition to the default list:
       * Username
       * Email address   
       * Departments to which employee belongs
       * Employee’s manager    
       * Security groups to which the employee is assigned
     * **Excluded Attributes**. Provide a semi-colon separated list of the LDAP Names of Active Directory attributes to exclude from the report.
     *  **Exclude Distinguished Name Suffixes**. Provide a semi-colon separated list of Distinguished Name suffixes. When set, the source will not ingest any records that contain the Distinguished Name suffixes specified.
     *  **Directory Filter**. Specifies a filter to use when searching for Domain Objects in Active Directory.
   * **Advanced Options for Logs**.
     * **Enable Timestamp Parsing**. Disable this option so that timestamps are not parsed. Disabling this option will stamp logs with the time at which the messages are received. For more information, see [Message time and receipt time](/docs/send-data/collector-faq/#message-time-receipt-time-and-searchable-time).
   *  **Processing Rules for Logs**. Create any processing rules you'd like for the new Source.
1. Click **Save**.

You can return to this dialog and edit the settings for the source at any time.

## Configuring sourceCategory using variables

Sumo Logic collector versions 19.216-22 and later allow you to define Source Category and Source Host metadata values with system environment variables from the host machine.

:::note
Not all sources can define a Source Host value.
:::

When configuring your source, specify the system environment variables by prepending sys. and wrapping them in double curly brackets `{{}}` in this form:

```
{{sys.VAR_NAME}}
```

Where VAR_NAME is an environment variable name, for example:

```
{{sys.PATH}}
```

You can use multiple variables, for example:

```
{{sys.PATH}}-{{sys.YourEnvVar}}
```

<img src={useBaseUrl('img/send-data/environment-variable-usage.png')} alt="Multiple variables" style={{border: '1px solid gray'}} width="500" />

:::tip
The example above uses a hyphen (`-`) character to separate variable components. Separator characters are not required. Curly brackets and spaces are not allowed. Underscores and hyphens are recommended.
:::

You can incorporate text in the metadata expression, for example:

```
AnyTextYouWant_{{sys.PATH}}_{{sys.YourEnvVar}}
```

If a user-defined variable does not exist, that portion of the metadata field will be blank.

## Filtering AD objects in the collector configuration

When configuring the Windows Active Directory Inventory source, there are several options within the Attributes section to filter out specific AD objects. This section explains how to use these options and provides examples for each.

### Directory Filter

The Directory Filter allows you to use LDAP queries to filter AD objects based on various properties. This is the recommended method for filtering by properties other than the distinguished name.

For example, to filter AD objects where the department is Sales, use the following LDAP filter:

```
Get-ADUser -LDAPFilter "(&(objectClass=user)(department=Sales))"
```

**Usage in Directory Filter**

```
(&(objectClass=user)(department=Sales))
```

Before applying this filter in the source configuration, you can verify it by running the PowerShell query provided above.

Another common filter is to get all user objects:

```
(&(objectClass=user)(objectCategory=person))
```

This yields AD objects with the following class:

```
top;person;organizationalPerson;user
```

### Exclude distinguished name suffixes

The Exclude Distinguished Name Suffixes option filters AD objects based solely on the distinguishedName property. This method is useful when you want to exclude objects from specific organizational units or domains.

For example, to exclude objects from a specific OU:

```
OU=Sales,DC=example,DC=com
```

### Excluded attributes

The Excluded Attributes option can be used to exclude specific attributes from being collected but does not filter out entire objects. This option is more relevant for privacy or compliance requirements where certain data fields should not be retrieved.

### Summary of filtering options

- **Directory Filter**. Use for filtering based on various AD properties using LDAP queries.
- **Exclude Distinguished Name Suffixes**. Use for filtering based on the distinguishedName property.
- **Excluded Attributes**. Use for excluding specific attributes from being collected.

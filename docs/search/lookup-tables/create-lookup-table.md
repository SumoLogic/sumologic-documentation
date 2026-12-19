---
id: create-lookup-table
title: Create a Lookup Table
description: Learn how to create and manage lookup tables in Sumo Logic to enrich your searches and join logs with external metadata sources efficiently.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import LookupTableLimits from '../../reuse/lookup-table-limits.md';

This section has instructions for creating lookup tables using the Sumo Logic UI.

For additional articles about lookup tables, see the following:
* To update, export, and share lookup tables, see [Manage and Update Lookup Tables](manage-update-lookup-tables.md). 
* To configure a lookup table for use in Cloud SIEM, see [Configure an Entity Lookup Table](/docs/cse/records-signals-entities-insights/configure-entity-lookup-table/).
* To populate a lookup table with Cloud SIEM inventory data, see [Save Inventory Data to a Lookup Table](/docs/cse/administration/save-inventory-data-lookup-table/).

:::tip
You can also use the [Lookups API](https://api.sumologic.com/docs/#tag/lookupManagement) to create and manage lookup tables. 
:::

import TerraformLink from '../../reuse/terraform-link.md';

:::tip
You can use Terraform to provide a lookup table with the [`sumologic_lookup_table`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/lookup_table) resource.

<TerraformLink/>
:::

## Introduction to lookup tables

A lookup table is a table of data hosted on Sumo Logic that you can use to enrich the log data received by Sumo Logic. For example, in a Sumo Logic log search, you would refer to a lookup table of user account data to map the user ID in an incoming log to a row in the lookup table, and return other attributes of that user, for instance, email address or phone number. The fields you look up appear as part of your search results. 

## Key facts about lookup tables

Before you create or update a lookup table, note the following.

### Size limits

* Lookup files can be up to 100 MB in size. If the .csv file contains duplicate rows (rows with the same primary key) the duplicate rows are included in the file size calculation, and apply toward the 100 MB limit.
* The maximum length for a primary key string field is 1,024 characters.
* The total size of any row cannot be larger than 200 KB.

### Lookup table naming

A lookup table cannot have a forward slash (`/`) in its name or be stored in a folder with a forward slash in the name.

### Reserved keywords

When you create a lookup table schema, note the following requirements:

* The following strings are reserved (case-insensitive) and should not be used as field names:

    "pkv", "tid-cid-s", "mt", "tid-sk-1", "tid-sk-2", "tid-sk-3", "tid-sk-4", "tid-sk-5", "tid-sk-6", "tid-sk-7", "tid-sk-8", "tid-sk-9", "tid-sk-10", "tid-sk-11", "tid-sk-12", "tid-sk-13", "tid-sk-14", "tid-sk-15", "tid-sk-16", "tid-sk-17", "tid-sk-18", "tid-sk-19", "tid-sk-20", "`_messagetime`", "`_receipttime`", "`_sourceCategory`", "`_sourceHost`", "`_sourceName`", "`_source`", "`_sourceid`", "`_collector`", "`_collectorId`", "`_view`", "`_index`"

* Field names cannot contain two tilde characters in a row (`~~`). 
* Field names are not case-sensitive. For example, you cannot have both "Name" and "name" fields.

### Lookup tables and search templates

The ability to reference a field in a new-style lookup table in a [search template](/docs/search/get-started-with-search/build-search/search-templates) is not supported. However, you can refer to [classic lookup tables](/docs/search/search-query-language/search-operators/lookup-classic) in search templates.  

### How many lookup tables can you have?

The number of lookup tables you can have depends on what type of Sumo Logic account you have, as shown in the table below.

<LookupTableLimits/>

## Create a lookup table

This section has instructions for creating a lookup table using the Sumo Logic UI. You can create the lookup table schema only, or create and
populate the table by uploading a .csv file.

:::tip
You can also use the [Lookups API](https://api.sumologic.com/docs/#tag/lookupManagement) to create a lookup table. 
:::

### Create a lookup table schema

Follow these instructions to create a new lookup table and define its
schema without populating the table.

1. Go to your **Library**.
1. Navigate to the folder where you want to create the lookup table.
1. Click **Add New** and then select **New Lookup**.  <br/><img src={useBaseUrl('img/search/lookup-tables/new-lookup-button.png')} alt="Lookup list" style={{border: '1px solid gray'}} width="800" />
1. The **Create Lookup Table** page appears. <br/><img src={useBaseUrl('img/search/lookup-tables/create-lookup-table.png')} alt="Create lookup table" style={{border: '1px solid gray'}} width="800" />
   * **Lookup Name**. Enter a name for the lookup table.
   * **Description** (Optional).  Enter a description of the lookup table.
   * **Do you want a TTL for table entries?** A TTL specifies a time limit beyond which an unchanged row in the table is unavailable for reads and is deleted. For example, if you set a TTL of 5 minutes for a lookup table, when 5 minutes pass without a row being updated, that row is no longer returned by lookups and is deleted from the lookups table. A TTL is useful for managing the freshness of the data and the size of the table.
       1. Click **Yes** if you want to set a TTL.
       1. Enter an integer value in the **Duration** field, and select a unit of time from the dropdown:  **Seconds**, **Minutes** (default), **Hours**, or **Days**.
   * **Size Limit Handling**. This option controls how additions to the lookup table are handled when it reaches its size limit (100 MB).
       * **Stop Incoming Data**. Once the lookup table size limit is reached, no new data is added to the table. 
       * **Delete Old Data**. The rows that have been modified or updated least recently are replaced by new rows.
   * **How do you want to create lookup?** Click **Create Schema only**.
1. The page displays a **Schema** section. <br/><img src={useBaseUrl('img/search/lookup-tables/schema.png')} alt="Schema" style={{border: '1px solid gray'}} width="800" />
1. **Schema**. For the first column in the table, enter:
    * **Field**. Enter a name for the field. As you name your fields, note reserved keywords listed in [Reserved keywords](create-lookup-table.md).
    * **Value Type**. Choose the value type: Boolean, int, long, double, or string (default).
    * **Primary Key**. Click the **Yes** check box if the field is part of the primary key for the table. If your table's primary key is a composite key, select this check box for each field that is part of the key. You need to define a primary key for your lookup table.
1. To add another column to the table, click the plus sign to the right of the first column and repeat the previous step.
1. To remove a column from the table, select **Delete Column** from the three-dot kebab menu.
1. When you are done adding columns, click **Create**. 

### Create a lookup table from a .csv file

Follow these instructions to create and populate a lookup table with the contents of a .csv file.

Before you start, create a .csv file containing the rows you want to put in the new lookup table. The file should have a .csv extension, and not be larger than 100 MB. The first row of the table should contain the names of the fields in the table.

For example: `username,IPAddress,region`

:::note
No spaces are allowed between quotes and values for field names. For example, `"name"` is allowed, but `" name"` is not.
:::

As you name your fields, note the information in [Reserved keywords](#reserved-keywords).

1. Go to your **Library**.
1. Click **Add New** and then select **New Lookup**.<br/><img src={useBaseUrl('img/search/lookup-tables/new-lookup-button.png')} alt="New lookup button" style={{border: '1px solid gray'}} width="800" />
1. Enter the following on the **Create Lookup Table** page:
   * **Lookup Name**. Enter a name for the lookup table.
   * **Description** (Optional). Enter a description of the lookup table.
   * **Do you want a TTL for table entries?** A TTL specifies a time limit beyond which an unchanged row in the table is unavailable for reads and is deleted. For example, if you set a TTL of 5 minutes for a lookup table, when 5 minutes pass without a row being updated, that row is no longer returned by lookups and is deleted from the lookups table. A TTL is useful for managing the freshness of the data and the size of the table. 
       * Click **Yes** if you want to set a TTL.
       * Enter an integer value in the **Duration** field, and select a unit of time from the dropdown:  **Seconds**, **Minutes** (default), **Hours**, or **Days**.
   * **How do you want to create lookup?** Click **Upload File**.
1. The **Upload File** section appears.<br/><img src={useBaseUrl('img/search/lookup-tables/upload-file.png')} alt="Upload file" style={{border: '1px solid gray'}} width="800" />
   * **Advanced Upload Settings** (Optional). If your .csv file is encoded in a format other than UTF-8, select the format from the dropdown.
1. Click **Upload**.
1. Navigate to the file you want to upload and click **Open**.
1. The **Schema** section of the page refreshes, and displays up to 10 rows from the .csv file you uploaded.<br/><img src={useBaseUrl('img/search/lookup-tables/create-by-upload.png')} alt="Create by upload" style={{border: '1px solid gray'}} width="800" />
1. For each column in the table:
    * **Value Type**. Choose the value type: Boolean, int, long, double, or string (default).
    * **Primary Key**. Click the **Yes** check box if the field is part of the primary key for the table. Defining a primary key for your lookup table is required.
1. Click **Create** in the upper right of the page.

## View lookup tables content

### View the contents of a single lookup table

1. Go to your **Library**.
1. Click in the search bar, and select **Lookup Tables** from the dropdown.  <br/><img src={useBaseUrl('img/search/lookup-tables/search-for-lookups.png')} alt="Search for lookups" style={{border: '1px solid gray'}} width="200" />
1. Hover over the lookup table you want to view, and select **Open** from the three-dot kebab menu.
1. The view page for the lookup table appears. It displays a preview of the contents of the lookup table, up to 10 rows.  <br/><img src={useBaseUrl('img/search/lookup-tables/lookup-created.png')} alt="Lookup created" style={{border: '1px solid gray'}} width="800" />
1. To view the complete contents of the lookup table, click **View Data**.
1. A Sumo Logic search tab opens and a `cat` command is run on your table. <br/><img src={useBaseUrl('img/search/lookup-tables/view-lookup-table.png')} alt="View lookup table" style={{border: '1px solid gray'}} width="800" />

### Find a lookup table path

When you run search operators that work with lookup tables (described in the following section), you need to know the path to the lookup table in the Sumo Logic Library. The path can be determined in a couple of ways:

* From the **Actions** menu on the lookup table page. <br/><img src={useBaseUrl('img/search/lookup-tables/copy-path-actions-menu.png')} alt="Copy path actions menu" style={{border: '1px solid gray'}} width="800" />
* From the three-dot kebab menu for a lookup table in the Sumo Logic Library.  <br/><img src={useBaseUrl('img/search/lookup-tables/copy-path-lib.png')} alt="Copy path library menu" style={{border: '1px solid gray'}} width="800" />

### Find lookup tables content with search operators

You can use the following operators with lookup tables in Sumo Logic log searches and in Cloud SIEM rules:

* `cat`. You can view the contents of a lookup table using the `cat` operator in a Sumo Logic log search tab. For more information, see [cat](/docs/search/search-query-language/search-operators/cat).
* `lookup`. You can use the `lookup` operator to return one or more fields from a lookup table. For more information, see [lookup](/docs/search/search-query-language/search-operators/lookup).
* `lookupContains`. You can use the `lookupContains` operator to see whether a key exists in a lookup table. For more information, see [lookupContains](/docs/search/search-query-language/search-operators/lookupcontains).
* `save`. You can use the `save` operator to save the results of a Sumo Logic log query to a lookup table you created using the Lookup UI or API. For more information, see [save](/docs/search/search-query-language/search-operators/save).

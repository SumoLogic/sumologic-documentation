---
title: AWS Athena
description: ''
---
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/aws.png')} alt="AWS Athena icon" width="50"/>

***Version: 1.4.0  
Updated: December 18, 2026***

[Amazon Athena](https://docs.aws.amazon.com/athena/) is a cloud-based service that enables you to run SQL queries on data stored in Amazon S3 without the need to set up any infrastructure. It is a serverless, pay-per-query service that makes it easy to analyze large amounts of data.
  
* **Run Query** *(Enrichment)* - Runs an SQL query in Amazon Athena, waits for it to finish (up to 800 seconds), and returns the first page of its results. Use this action for short queries during triage. For long-running queries, use **Start Query** followed by **Get Query Results** or **Check Run Query Status**.
* **Check Run Query Status** *(Scheduled)* - Checks the state of an Amazon Athena query by its query execution ID every minute for up to 30 minutes. It returns the first page of results when the query succeeds. Use it after **Start Query** for long-running queries. If more rows exist, it returns a `NextToken` for use with **Get Query Results**.
* **Start Query** *(Enrichment)* - Start a query execution.
* **Get Query Execution** (*Enrichment*) - Returns the details of a single query execution or a list of up to 50 query executions.
* **Get Query Results** *(Enrichment)* - Streams the results of a single query execution specified by the Query Execution ID. Supports pagination with the optional **Limit** field (up to 1,000) and the `NextToken` output.
* **Cancel Query** (*Enrichment*) - Stops a query execution.
* **List Databases** (*Enrichment*) - Lists the databases in the specified data catalog. Supports pagination with the optional **Limit** field (up to 50) and the `NextToken` output.
* **List Workgroups** *(Enrichment)* - Lists available workgroups for the account. Supports pagination with the optional **Limit** field (up to 50) and the `NextToken` output.
* **List Table Metadata** (*Enrichment*) - Lists the metadata for the tables in the specified data catalog database. Supports pagination with the optional **Limit** field (up to 50) and the `NextToken` output.

## Amazon Athena configuration

To [get access key and secret access key](https://docs.aws.amazon.com/athena/latest/ug/key-management.html), you will need to follow these steps:

1. Sign in to your [AWS Management Console](https://console.aws.amazon.com/).
1. Click your account name in the top-right corner of the screen and select **My Security Credentials** from the drop-down menu.
1. Click the **Access keys** section in the left-hand menu.
1. Click the **Create New Access Key** button.
1. Your new access key and secret access key will be displayed on the screen. Make sure to copy and save them in a secure location as you will not be able to access them again.

## Configure Amazon Athena in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationsAuthAWS from '../../../reuse/integrations-authentication-aws.md';
import IAMConfiguration from '../../../reuse/automation-service/aws/iam-configuration.md';
import AWSRegions from '../../../reuse/automation-service/aws/region.md';
import AWSAccesskey from '../../../reuse/automation-service/aws/access-key.md';
import AWSSecret from '../../../reuse/automation-service/aws/secret.md';
import AWSIAMRole from '../../../reuse/automation-service/aws/iam-role.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>

* <IntegrationLabel/>
* <AWSRegions/>
* <AWSAccesskey/>
* <AWSSecret/>
* <AWSIAMRole/>
* <IntegrationTimeout/>
* <IntegrationCertificate/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/misc/aws-athena-configuration.png')} style={{border:'1px solid gray'}} alt="AWS Athena configuration" width="400"/>

For information about Amazon Athena, see [Athena documentation](https://docs.aws.amazon.com/athena/).

<IntegrationsAuthAWS/>

### AWS IAM role-based access

<IAMConfiguration/>

## Required Permissions
```
  athena:StartQueryExecution
  athena:GetQueryExecution
  athena:GetQueryResults
  athena:StopQueryExecution
  athena:ListDatabases
  athena:ListWorkGroups
  athena:ListTableMetadata
  glue:GetDatabase
  glue:GetDatabases
  glue:GetTable
  glue:GetTables
  glue:GetTableVersion
  glue:GetTableVersions
  s3:GetObject
  s3:PutObject
  s3:ListBucket
```

## Pagination

The **List Databases**, **List Workgroups**, **List Table Metadata**, and **Get Query Results** actions return one page of results per call. Use the optional **Limit** field to set the page size. The maximum is 50 for **List Databases**, **List Workgroups**, and **List Table Metadata**, and 1,000 for **Get Query Results**. If more results exist, the response includes a `NextToken` output field. To get the next page, enter that value in **Next Token** on the next call.

## Limitations

Local [Automation Bridge](/docs/platform-services/automation-service/automation-service-bridge/) is not supported in this version.

## External Libraries

* [AWS Athena](https://github.com/boto/boto3/blob/develop/LICENSE)

## Troubleshooting

* `Query is required`. Provide a value in the **Query** field of **Run Query** or **Start Query**.
* `Query Execution ID is required` or `Query Execution IDs are required`. Provide a value in the **Query Execution ID** field. Use **Start Query** to get a query execution ID.
* `Catalog Name is required` or `Database is required`. Provide the missing value in **List Databases** or **List Table Metadata**. Use **List Databases** to find a valid database name.

## Change Log

| Version | Date | Description |
|:--|:--|:--|
| v1.4.0 | December 18, 2026 | <ul><li>Added the optional **Limit** field and a `NextToken` output for pagination to the **List Databases**, **List Workgroups**, **List Table Metadata**, and **Get Query Results** actions.</li><li>Added the **Check Run Query Status** action for queries that may take longer than 15 minutes.</li><li>Added input validation, clearer error messages, and field hints to all actions.</li></ul> |
| v1.3 | July 23, 2026 | Resolved an issue where the integration fails due to deprecated dependency warnings. |
| v1.2 | July 29, 2025 | Added support for IAM role authentication. Users can now authenticate using an AWS IAM Role in addition to access key–based authentication. |
| v1.1 | June 15, 2023 | Updated the integration with Environmental Variables. |
| v1.0 | February 22, 2023 | Initial release of the AWS Athena integration. |

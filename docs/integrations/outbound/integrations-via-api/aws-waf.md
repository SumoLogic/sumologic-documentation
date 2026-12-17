---
title: AWS WAF
description: ''
---
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/aws.png')} alt="aws" width="50"/>

***Version: 1.2.0  
Updated: December 18, 2026***

## Overview

### Purpose

[AWS WAF](https://docs.aws.amazon.com/waf/) is a web application firewall that helps protect web applications from attacks by allowing you to configure rules that allow, block, or monitor (count) web requests based on conditions that you define.
This integration is designed to manage and retrieve WAF security configurations, including IP sets, regex pattern sets, rule groups, and web access control lists (web ACLs). It enables you to define, update, delete, and retrieve security rule assets that inspect and control web request traffic.

### Use cases

* Creating and managing IP allowlists/denylists
* Defining regex-based pattern rules for request inspection
* Grouping multiple rules in custom rule groups
* Fetching details and summaries of rule components
* Updating existing rules in response to new threats

### Supported versions

This integration supports WAFv2 API actions and works with resources.
It is compatible with all standard environments where WAFv2 actions are supported.

### Prerequisites

* IAM permissions for:
  * `wafv2:CreateIPSet, DeleteIPSet, UpdateIPSet, GetIPSet, ListIPSets`
  * `wafv2:CreateRegexPatternSet, DeleteRegexPatternSet, ListRegexPatternSets`
  * `wafv2:CreateRuleGroup, DeleteRuleGroup, GetRuleGroup, ListRuleGroups`
  * `wafv2:GetWebACL, ListWebACLs, ListResourcesForWebACL`
  * `wafv2:GetManagedRuleSet, ListManagedRuleSets, ListAvailableManagedRuleGroups`
* Proper region selection for WAFv2 API calls (`regional` or `global` scope)
* An AWS access key and secret access key, or an IAM role that Sumo Logic can assume.

### Limitations

* Regex complexity may be limited by the WAF regex engine's constraints.
* All changes require propagation time before taking effect (~1-2 minutes).

## Actions

* **Create IP Set** (*Containment*) -  Creates an IPSet, used to identify web requests that originate from specific IP addresses or ranges of IP addresses.
* **Create Regex Pattern Set** (*Containment*) - Creates a RegexPatternSet, which you reference in a RegexPatternSetReferenceStatement, to have AWS WAF inspect a web request component for the specified patterns.
* **Create Rule Group** (*Containment*) - Creates a RuleGroup per the specifications provided.
* **Delete IP Set** (*Containment*) - Deletes the specified IPSet.
* **Delete Regex Pattern Set** (*Containment*) - Deletes the specified RegexPatternSet.
* **Delete Rule Group** (*Containment*) - Deletes the specified RuleGroup.
* **Get IP Set** (*Enrichment*) - Retrieves the specified IPSet.
* **Get Managed Rule Set** (*Enrichment*) - Retrieves the specified managed rule set.
* **Get Rule Group** (*Enrichment*) - Retrieves the specified RuleGroup.
* **Get Web ACL** (*Enrichment*) - Retrieves the specified WebACL.
* **List Available Managed Rule Groups** (*Enrichment*) - Retrieves a list of managed rule groups that are available for you to use.
* **List IP Sets** (*Enrichment*) - Retrieves a list of IPSetSummary objects for the IP sets that you manage.
* **List Managed Rule Sets** (*Enrichment*) - Retrieves the managed rule sets that you own.
* **List Regex Pattern Sets** (*Enrichment*) - Retrieves a list of RegexPatternSetSummary objects for the regex pattern sets that you manage.
* **List Resources for Web ACLs** (*Enrichment*) - Retrieves a list of the Amazon Resource Names (ARNs) for the regional resources that are associated with the specified web ACL.
* **List Rule Groups** (*Enrichment*) - Retrieves a list of RuleGroupSummary objects for the rule groups that you manage.
* **List Web ACLs** (*Enrichment*) - Retrieves a list of WebACLSummary objects for the web ACLs that you manage.
* **Update IP Set** (*Containment*) - Updates the specified IPSet.

## Configure AWS WAF in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationsAuthAWS from '../../../reuse/integrations-authentication-aws.md';
import AWSRegions from '../../../reuse/automation-service/aws/region.md';
import AWSAccesskey from '../../../reuse/automation-service/aws/access-key.md';
import AWSSecret from '../../../reuse/automation-service/aws/secret.md';
import AWSIAMRole from '../../../reuse/automation-service/aws/iam-role.md';
import IAMConfiguration from '../../../reuse/automation-service/aws/iam-configuration.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>

* <IntegrationLabel/>
* <AWSAccesskey/>
* <AWSSecret/>
* <AWSIAMRole/>
* **Session Token**. Enter the session token if you are using [temporary credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html).
* <AWSRegions/>
* **Scope**. Select the scope for WAF ([**Regional** or **CloudFront**](https://docs.aws.amazon.com/waf/latest/developerguide/how-aws-waf-works-resources.html)).
* <IntegrationTimeout/>
* <IntegrationCertificate/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/aws-waf/aws-waf-configuration.png')} style={{border:'1px solid gray'}} alt="AWS WAF configuration" width="400"/>

<IntegrationsAuthAWS/>

### AWS IAM role-based access

Provide either an access key and secret access key, or an IAM Role ARN. Do not provide both.

<IAMConfiguration/>

For information about AWS WAF, see [AWS WAF documentation](https://docs.aws.amazon.com/waf/).

## Usage

### Basic usage

* Create an IP Set (allow/block IPs).
* Create a Regex Pattern Set (match request components).
* Group rules using Rule Groups.
* Retrieve or list existing components for monitoring or inspection.

### Region and scope overrides

Each action has optional **Scope** and **AWS Region** fields. If you leave them empty, the action uses the values from the integration resource. With the **CloudFront** scope, the action always runs in `us-east-1`.

### Advanced usage

Bulk Listing and Auditing: List all rule groups, regex sets, IP sets, and WebACLs and map their usage across resources.

## API reference

### Configuration

Each API call uses the following structure:
* Method: Generally POST or GET depending on the action
* Authentication: AWS Signature V4
* Scope: REGIONAL or CLOUDFRONT

### Containment APIs

#### Create IP Set
* Method: POST
* Action: CreateIPSet
* Required Parameters:
  * Name (string)
  * Scope (REGIONAL | CLOUDFRONT)
  * Region
  * IPAddressVersion (IPV4 | IPV6)
  * Addresses (list of IPs or CIDRs)
  * Description (optional)

```python title="Sample Request (Python)"
client.create_ip_set(
    Name='BlockList',
    Scope='REGIONAL',
    IPAddressVersion='IPV4',
    Addresses=['x.x.x.x/24'],
    Description='Block bad IPs'
)
```

```json title="Sample Response (JSON)"
{
  "Summary": {
    "Name": "BlockList",
    "Id": "123abcde-4567-890a-bcde-1234567890ab",
    "ARN": "arn:aws:wafv2:us-east-1:123456789012:regional/ipset/BlockList/123abcde-4567-890a-bcde-1234567890ab",
    "Description": "Block bad IPs",
    "LockToken": "e1b2c3d4-5678-9101-1121-314151617181"
  }
}
```

#### Create Regex Pattern Set
* Method: POST
* Action: CreateRegexPatternSet
* Required Parameters:
  * Name, Scope, RegularExpressionList, Description (optional)

#### Create Rule Group
* Method: POST
* Action: CreateRuleGroup
* Required Parameters:
  * Name, Scope, Capacity, Rules, VisibilityConfig

#### Update IP Set
* Method: POST
* Action: UpdateIPSet
* Required Parameters:
  * ID, Name, Scope, Add/Remove IP Addresses

#### Delete IP Set / Regex Pattern Set / Rule Group
* Method: POST
* Action: Delete (Type)
* Required Parameters:
  * Name, ID, Scope, Region

### Enrichment APIs

#### Get IP Set / Rule Group / Web ACL / Managed Rule Set
* Method: GET
* Action: Get (Type), for example Get IP Set or Get Rule Group
* Required Parameters:
  * Id, Name, Scope

#### List IP Sets / Regex Pattern Sets / Rule Groups / Web ACLs / Managed Rule Sets
* Method: GET
* Action: List (Type)s
* Optional Parameters: Limit, NextMarker

#### List Resources for Web ACLs
* Method: GET
* Action: ListResourcesForWebACL
* Required Parameters:
  * WebACLArn

### Pagination

The **List** actions (**List IP Sets**, **List Regex Pattern Sets**, **List Rule Groups**, **List Web ACLs**, **List Managed Rule Sets**, and **List Available Managed Rule Groups**) return one page per call. Use **Limit** (1 to 100) to set the page size. If more results are available, the response includes a `NextMarker` value. Pass it to **Next Marker** in the next call to get the following page. Leave **Next Marker** empty for the first page.

### Rate limits and quotas

| API type | Quota/rate limit |
| :-- | :-- |
| IP sets per region  | 100 |
| Regex sets per region | 100 |
| Rule groups per region | 100 |
| API transactions (TPS) | ~5-10 TPS per account per API |

Limits may vary by region and can be increased via AWS Support.

## Troubleshooting

### Common issues

| Issue | Description | Solution |
| :-- | :-- | :-- |
| WAFNonexistentItemException | Occurs when trying to access or delete a non-existent resource. | Double-check the ID, Name, and Scope. Use List APIs to confirm existence. |
| WAFOptimisticLockException | Indicates a stale or missing LockToken when updating or deleting resources.  | Always fetch the latest LockToken using Get API before performing updates/deletes.  |
| WAFInvalidParameterException | One or more parameters are invalid or missing. |                              Verify that all required parameters are included and correctly formatted (for example, CIDR for IP sets). |
| AccessDeniedException  | Occurs when permissions are insufficient.  | Check IAM roles and policies assigned to the user or service making the request. Ensure `wafv2:*` permissions are included. |
| AWS Error (`Code`): `Message` | The action returns AWS errors in this format. | Use the error code to find the cause. For example, `AccessDeniedException` means the credentials or role lack permissions. |
| Invalid IP address or CIDR | **Create IP Set** and **Update IP Set** reject addresses that are not valid CIDR ranges. | Use CIDR notation with a prefix length, for example `192.0.2.44/32`. Do not use `/0`. A range must start at its network address (use `172.31.0.0/20`, not `172.31.0.1/20`). All addresses must match the IP Address Version. |
| Invalid tag | Tags are rejected when they are not in `key:value` format. | Use a comma-separated list such as `customer:royal,environment:prod`. |
| IAM role authentication fails | The role cannot be assumed. | Confirm the trust policy lists the Sumo Logic role for your deployment, the role has the permissions listed in Prerequisites, and you left **Access Key ID** and **Secret Access Key** empty. |
| CloudFront resources not found | Web ACLs with the **CloudFront** scope are not returned. | AWS WAF manages CloudFront resources in `us-east-1`. The integration uses this region automatically for the **CloudFront** scope. |
| Resource still appears after deletion. | A deleted IPSet, RuleGroup, and so on still seems accessible in the UI or APIs.  | Allow a few seconds for propagation. Use Get `<action-type>` or List `<action-type>` to confirm removal. |
| IP addresses not being blocked.  | Traffic from listed IPs still reaches the application. | Ensure the IPSet is attached to a WebACL and the WebACL is associated with the resource (for example, CloudFront or ALB). |


### FAQs

#### Can I reuse an IPSet in different rule groups?

Yes, an IPSet can be used in several rule groups or WebACLs. You do not need to create a new one for each use.

#### What’s the difference between REGIONAL and CLOUDFRONT scopes?

REGIONAL is used for AWS services like Application Load Balancers, API Gateway, and App Runner.

CLOUDFRONT is specifically for CloudFront distributions and needs to be managed in the US East (N. Virginia) region.

#### Why are my changes not showing up right away?

Updates can take a few moments to fully apply within AWS. Try retrieving the latest configuration using the appropriate Get API call to confirm.

#### What if the IP address I provide is not in CIDR format?

If the IP is not formatted correctly (for example, missing the CIDR suffix), AWS WAF will return a WAFInvalidParameterException. Make sure IPs follow the CIDR notation like 192.0.2.0/24.

### Support

* [AWS WAF documentation](https://docs.aws.amazon.com/waf/latest/developerguide/)
* [AWS WAF API reference](https://docs.aws.amazon.com/waf/latest/APIReference/)
* [Contact AWS support](https://aws.amazon.com/support)

## External libraries

* [boto3](https://github.com/boto/boto3/blob/develop/LICENSE)

## Change Log

### Version history
| Version | Date              | Description |
|:--|:------------------|:--|
| v1.2.0 | December 18, 2026 | <ul><li>Added IAM Role support. You can now authenticate with an AWS IAM role in addition to access keys.</li><li>Added validation and clearer error messages for IP addresses, tags, and numeric fields.</li><li>Added optional **Scope** and **AWS Region** fields to actions.</li><li>Improved field hints and pagination guidance for **List** actions.</li><li>Improved JSON output and proxy and session token handling.</li></ul> |
| v1.1 | March 26, 2025    | Added a new action: **Update IP Set**, which allows users to add or remove IPs from an existing IP Set. |
| v1.0 | April 19, 2024    | Initial release of the AWS WAF integration. |

### Deprecation notices
* NA

## Additional resources

For AWS WAF, Sumo Logic offers the [AWS WAF app](/docs/integrations/cloud-security-monitoring-analytics/aws-waf/) to visualize your AWS WAF data.
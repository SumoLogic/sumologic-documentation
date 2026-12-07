---
id: cse-normalized-classification
title: Cloud SIEM Normalized Classification
sidebar_label: Normalized Classification
description: Learn about Cloud SIEM's normalized classification fields, schema fields that have an enforced output defined by Cloud SIEM.
---



This topic describes how Cloud SIEM applies normalized classification to records. 

In Cloud SIEM records can be classified at two levels. First, all records are classified at a high level by record type. At a more detailed level, you can classify more specifically using normalized classification fields alongside the mapped attributes within a record.

## Record types

Every Cloud SIEM record has a record type. A record type classifies the nature of the event that the record describes. Cloud SIEM record types include **Authentication,** **Endpoint**, **NetworkHTTP** and so on.

A record’s type is set by the [log mapping](/docs/cse/schema/create-structured-log-mapping) that processes it. For more information, see [Cloud SIEM Record Types](/docs/cse/schema/cse-record-types).

## Normalized classification fields

For more granular classification of a record, Cloud SIEM uses *normalized classification fields*. These are special normalized schema fields that have an enforced output defined by Cloud SIEM. These fields provide a taxonomy that can be used to tie records from multiple vendors and products together in a standard way. Rather than holistically trying to describe a record as record type does, these fields exist alongside commonly used normalization schema fields which most often contain the what, where, and why of a particular record. This allows for far more dynamic and specific classification of a record than record type alone. 

Normalized classification fields are completely optional when creating a log mapping. When using normalized classification fields, it is best to consider whether a parallel normalized schema field exists for the record and whether there is an analogous enforced output available in the desired normalized classification field. These fields will most typically utilize the lookup unless the vendor log output exactly matches the enforced outputs or a constant value is assigned.

:::note
* When creating a log mapping, if the output value used for a given normalized classification field is not listed in the Enforced Output Values for that field, it will not be populated.
* Normalized classification fields are a new feature and will be backfilled to existing out-of-the-box mappings over time.
:::

## normalizedAction

Complementary to the [action](/docs/cse/schema/schema-attributes) field, the `normalizedAction` field describes the initiation of an activity in a
standard way across records. `normalizedAction` is meant to describe an attempt to perform an action, using the success boolean as a modifier to indicate whether or not the action was successful. Note that `normalizedAction` should be used with [normalizedResource](/docs/cse/schema/cse-normalized-classification) to indicate where an action was attempted, or the resource or entity upon which the action was attempted.

| Enforced Output Value | Description |
|:--|:--|
| allow | Use for actions synonymous with "allow". Such as in an event describing the attempt, successful or not, to permit an object or the occurrence of an activity. Common to actions pertaining to network traffic. |
| abort | Use for actions synonymous with "abort". Such as in an event describing the attempt, successful or not, of an interruption of an ongoing task. |
| access | Use for actions synonymous with "access". Such as in an event describing the attempt, successful or not, to open a file. Not to be confused with "inspect", which denotes access for the purpose of further examining a resource. |
| deny | Use for actions synonymous with "deny". Such as in an event describing the attempt, successful or not, to reject an object or the occurrence of an activity. Common to actions pertaining to network traffic. |
| bypass | Use for actions synonymous with "bypass". Such as in an event describing the attempt, successful or not, of the circumvention of a normal process for something. For example, network traffic not being subject to IDS/IPS rules. Common to actions directed at network traffic. |
| change | Use for actions synonymous with "change". Such as in an event describing the attempt, successful or not, to modify a resource. |
| clean | Use for actions synonymous with "clean". Such as in an event describing the attempt, successful or not, of the sanitization of a resource. Common in actions pertaining to anti-malware. |
| create | Use for actions synonymous with "create". Such as in an event describing the attempt, successful or not, to create a resource. |
| decrypt | Use for actions synonymous with "decrypt". Such as in an event describing the attempt, successful or not, of the decryption of a resource. |
| delete | Use for actions synonymous with "delete". Such as in an event describing the attempt, successful or not, to delete a resource. |
| disable | Use for actions synonymous with "disable". Such as in an event describing the attempt, successful or not, to render a resource inactive and/or unable. Common to actions pertaining to identity and access management. |
| domainLogon | Use for authentication activity related to accessing domain resources. Such as in an event describing the attempt, successful or not, to request a Kerberos TGT or access a network share. |
| enable | Use for actions synonymous with "enable". Such as in an event describing the attempt, successful or not, to render a resource active and/or able. Common to actions pertaining to identity and access management. |
| execute | Use for actions synonymous with "execute". Such as in an event describing the attempt, successful or not, to initiate the performance of a task. |
| ignore | Use for actions synonymous with "ignore". Such as in an event describing the attempt, successful or not, to disregard a resource or the occurrence of an activity. |
| inspect | Use for actions synonymous with "inspect". Such as in an event describing the attempt, successful or not, to submit a resource to further scrutiny. |
| install | Use for actions synonymous with "install". Such as in an event describing the attempt, successful or not, of the installation of a piece of software or hardware. |
| load | Use for actions synonymous with "load". Such as in an event describing the attempt, successful or not, to initialize a DLL file in process memory. |
| lock | Use for actions synonymous with "lock". Such as in an event describing the attempt, successful or not, to make a resource secure or inaccessible. Common to actions pertaining to identity and access management. |
| logoff | Use for actions synonymous with "logoff". Such as in an event describing the attempt, successful or not, of a computer, service, or user account logging off. |
| logon | Use for actions synonymous with "logon". Such as in an event describing the attempt, successful or not, of a computer, service, or user account logging in to a specific machine. |
| quarantine | Use for actions synonymous with "quarantine". Such as in an event describing the attempt, successful or not, of isolating a resource. Common in actions pertaining to anti-malware. |
| receive | Use for actions synonymous with "receive". Such as in an event describing the attempt, successful or not, to accept the arrival of a resource. Common to actions pertaining to e-mail. |
| reset | Use for actions synonymous with "reset". Such as in an event describing the attempt, successful or not, to discard the current state of a resource. Common to actions pertaining to network traffic and identity access management depending on context. |
| restore | Use for actions synonymous with "restore". Such as in an event describing the attempt, successful or not, to re-establish the prior state of a resource. Common to actions pertaining to backups. |
| scan | Use for actions synonymous with "scan". Such as in an event describing the attempt, successful or not, to initiate a scan of a resource. Common to actions pertaining to anti-malware. |
| send | Use for actions synonymous with "send". Such as in an event describing the attempt, successful or not, to dispatch a resource. Common to actions pertaining to e-mail. |
| start | Use for actions synonymous with "start". Such as in an event describing the attempt, successful or not, of the initiation of an activity. |
| stop | Use for actions synonymous with "stop". Such as in an event describing the attempt, successful or not, of the cessation of an activity. |
| uninstall | Use for actions synonymous with "uninstall". Such as in an event describing the attempt, successful or not, of the removal of a piece of software or hardware. |

## normalizedResource

Complementary to the [resource](/docs/cse/schema/schema-attributes) field, this field describes the resource being acted upon or otherwise referenced within a record in a standard way across records. Intended to be used to provide further normalized context to a record, particularly in tandem with [normalizedAction](/docs/cse/schema/cse-normalized-classification).

| Enforced Output Value | Description |
|:--|:--|
| account | Use where the resource being acted upon or referenced in a record pertains to an account. |
| application | Use where the resource being acted upon or referenced in a record pertains to an application. |
| backup | Use where the resource being acted upon or referenced in a record pertains to a backup. |
| bucket | Use where the resource being acted upon or referenced in a record pertains to a specific bucket. Common in cloud computing. |
| database | Use where the resource being acted upon or referenced in a record pertains to a database. |
| directory | Use where the resource being acted upon or referenced in a record pertains to a directory or similar hierarchical organizational unit. |
| email | Use where the resource being acted upon or referenced in a record pertains to email or email delivery. |
| file | Use where the resource being acted upon or referenced in a record pertains to a file. |
| group | Use where the resource being acted upon or referenced in a record pertains to a group, for example, an organizational unit, security group, user group, computer group, access control list, and so on. |
| instance | Use where the resource being acted upon or referenced in a record pertains to a specific machine instance, typically virtual. Common in cloud computing. |
| key | Use where the resource being acted upon or referenced in a record pertains to a cryptographic key. |
| malware | Use where the resource being acted upon or referenced in a record pertains to malware itself or the prevention, detection, or removal of malware. |
| network | Use where the resource being acted upon or referenced in a record is or pertains to network traffic. |
| operating system | Use where the resource being acted upon or referenced in a record pertains to an operating system component. |
| process | Use where the resource being acted upon or referenced in a record pertains to a process |
| role | Use where the resource being acted upon or referenced in a record pertains to a role. Common in cloud computing. |
| scheduled task | Use where the resource being acted upon or referenced in a record pertains to a scheduled task or analogous functionality. |
| service | Use where the resource being acted upon or referenced in a record pertains to a service. |

## normalizedCause

Complementary to the [cause](/docs/cse/schema/schema-attributes) field, this field describes the reason for any particular outcome in a record in a standard way.

|  Enforced Output Value |  Description |
|:--|:--|
| incorrect password | For a record describing an authentication failure where the cause of the failure was an incorrect password. |
| incorrect username | For a record describing an authentication failure where the cause of the failure was an incorrect username. |
| failed challenge | For a record describing an authentication failure where the cause of the failure was a failed multi-factor authentication challenge or other secondary authentication challenge, such as a security question. |
| system error | For a record describing a failed operation where the cause of the failure was a system error. |
| allow list | For a record describing the successful outcome of an operation based on the presence of an object on an allow list. For instance, an Allow ACL. |
| deny list | For a record describing the failed outcome of an operation based on the presence of an object on a deny list. For instance, a Deny ACL. |

### success

True or false showing whether or not an action or event recorded in a log was successful. This field is either defined as a constant or based on a lookup in a mapping.

Network traffic control events are an exception. For devices that allow or deny traffic, such as firewalls, proxies, and web application firewalls, `success` reflects whether the traffic was permitted to complete, not whether the device enforced its policy. Allowed traffic has `success` set to `true` and a `normalizedAction` of `allow`. Denied, blocked, dropped, or reset traffic has `success` set to `false` and a `normalizedAction` of `deny`. For an example, see [Firewall Denied Traffic](#firewall-denied-traffic).

## normalizedSeverity

Severity score on a scale of 0 to 10 with 0 being informational and 10 being critical. This is defined either explicitly per mapping or by a lookup to normalize a vendor specific severity level. Certain normalized threat rules will use normalizedSeverity to pass a dynamic severity into the signal.

### Examples

#### Failed User Logon

|                        |                    |
|:------------------------|:--------------------|
| **Record Type**        | Authentication     |
| **normalizedAction**   | logon              |
| **normalizedResource** | account            |
| **normalizedCause**    | incorrect password |
| **success**            | false              |

#### Firewall Denied Traffic

|                        |           |
|:------------------------|:-----------|
| **Record Type**        | Network   |
| **normalizedResource** | network   |
| **normalizedAction**   | deny      |
| **normalizedCause**    | deny list |
| **success**            | false     |
| **normalizedSeverity** | 2         |

#### Successful Process Execution

|                        |                 |
|:------------------------|:-----------------|
| **Record Type**        | EndpointProcess |
| **normalizedResource** | process         |
| **normalizedAction**   | execute         |
| **success**            | true            |

#### Successful Account Management

|                        |         |
|:------------------------|:---------|
| **Record Type**        | Audit   |
| **normalizedAction**   | change  |
| **normalizedResource** | account |
| **success**            | true    |

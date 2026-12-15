---
id: preconfigure-machine-collect-remote-windows-events
title: Preconfigure a Machine for Remote Windows Events
description: Configure user accounts and firewall settings on Windows Server 2012+ to allow a Sumo Logic Remote Windows Event Log Source to collect events remotely.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Use the instructions in this topic to configure a system for remote access by a Remote Windows Event Log source. For information on collecting local Windows Event Logs, see [Configure a Local Windows Event Log Source](local-windows-event-log-source.md).

:::important
Windows events can only be collected remotely from systems running Windows Server 2012 or later.
:::

:::tip
Once this is configured, see [Remote Windows Event Log Benchmarks](/docs/send-data/ic-vs-ot-collector-performance-benchmarks/remote-windows-event-log-benchmarks/) for expected CPU usage and throughput at scale. WinRM has a delivery ceiling that's independent of collector version.
:::

There are two primary configuration requirements to enable remote event log collection:

1. The user account specified in the source needs to have permissions to read the event log remotely
1. The firewall on the remote machine needs to be configured to allow inbound connections for reading the event log

## User account

When configuring the source, you will enter a domain name, user name, and password. This user account will be used by the collector to perform the remote collection of event log records. The credentials are stored in Sumo Logic's database encrypted and in the collector's memory. The account needs to be configured such that it has permissions to read the event log from each of the specified remote systems.

<img src={useBaseUrl('img/send-data/remotewin-sourceuser.png')} alt="User account configuration" style={{border: '1px solid gray'}} width="500" />

An account has permissions to read events remotely if it is either a local Administrator or a member of the Event Log Readers local group on the target system.  As a security best practice, it is recommended that a non-administrator account is used.

## UI

1. Open the Computer Management app (compmgmt.msc)
1. Navigate to **Local Users and Groups**, and select **Groups.**<br/><img src={useBaseUrl('img/send-data/remotewin-localgroups.png')} alt="Select Groups" style={{border: '1px solid gray'}} width="800" />
1. Double-click the Event Log Readers group, and add the account as a new member.<br/><img src={useBaseUrl('img/send-data/remotewin-logreaders.png')} alt="Event Log Readers properties" style={{border: '1px solid gray'}} width="400" />

### Command line

A user can be added to the Event Log Readers local group using the following command line:

```
net localgroup "Event Log Readers" <domain\username> /add
```

## Firewall configuration 

To allow for remote systems to read the Windows event log, a set of inbound firewall exceptions must be enabled.

### UI

1. Open the Windows Firewall with Advanced Security app (wf.msc).
1. On the left panel, select **Inbound Rules**
1. Scroll down to the set of rules named **Remote Event Log Management**. Enable all of the Remote Event Log Management rules, to permit inbound traffic.

<img src={useBaseUrl('img/send-data/remotewin-firewall.png')} alt="Remote Event Log Management rules" style={{border: '1px solid gray'}} width="800" />

<img src={useBaseUrl('img/send-data/remotewin-firewallrule.png')} alt="Remote Event Log Management properties" style={{border: '1px solid gray'}} width="500" />

For each of these firewall rules, you can do fine-grained scoping to allow traffic only from domain systems, only from particular accounts, only from certain IP ranges, and so forth. Appropriate settings will depend on your organization's IT infrastructure and security policies.

<img src={useBaseUrl('img/send-data/remotewin-firewalladvanced.png')} alt="Remote Event Log Management properties advanced tab" style={{border: '1px solid gray'}} width="500" />

### Command line

You can configure firewall rules from the command line with the **netsh** command:

```
rem Enables all rules in the Remote Event Log Management group, for all network profiles
netsh advfirewall firewall set rule group="Remote Event Log Management" new enable=yes
```

**netsh** also supports fine-grained firewall configuration. For details on these parameters, see the **netsh advfirewall** [documentation](https://technet.microsoft.com/en-us/library/dd734783(v=ws.10).aspx#BKMK_3_set).

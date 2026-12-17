---
id: linux
title: Linux Cloud Security Monitoring and Analytics
sidebar_label: Linux
description: Introduction to Linux Cloud Security Monitoring and Analytics.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/integrations/cloud-security-monitoring-analytics/SecMon_Linux.png')} alt="Linux Cloud Security Monitoring and Analytics icon" width="100"/>

The Cloud Security monitoring and Analytics app for Linux ingests any distribution of linux data to gain a better understanding of your production environments, and surface relevant insights by tuning out-of-the-box content to align with your security team’s focus. Consolidate analytics across various instances by wildcarding on data sources and gain full visibility into your Linux data for both monitoring and analytics use cases.

Follow the steps in this topic to install or uninstall a collector on Linux. See [Installed Collectors](/docs/send-data/installed-collectors/sources) for information on other OSs.

## System requirements

* Linux, major distributions 64-bit, or any generic Unix capable of running Java 1.8
* Single core, 512MB RAM
* 8GB disk space
* Package installers require TLS 1.2 or higher.

## Collecting data for the Linux integration

### Download the collector

Download the collector in either of the following ways:

* Sumo Logic
    1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
    1. Click **Add Collector**.
    1. Click **Installed Collector**.
    1. Click the link for the collector to begin the download.
* Browser 
    1. Open a browser.
    1. Enter the static URL for your pod. See [Download a Collector from a Static URL](/docs/send-data/installed-collectors/collector-installation-reference/download-collector-from-static-url/) for a list of URLs for your deployment pod. The download begins immediately.

### Install the collector on Linux

Choose one of these methods to install the Collector:

<details>
<summary>Install Using the UI Installer</summary>

Run the installer on your server with root or Administrator privileges. If you are not logged in as root or Administrator, you might be prompted to reauthenticate to your system when you start the UI Installer.

1. Open the downloaded installer file.
1. If prompted, enter the root or Administrator user name and password for the system.
1. Open the wizard to show the Welcome page. Click **Next**.
1. Accept the license agreement and click **Next**.
1. Browse to select a location for the collector or accept the default and click **Next** to install the Collector files on your machine.
1. The Installer displays the summary of the default settings. If you want to change any of these, click Advanced UI Installer Settings and follow the instructions. Click **Next**.
1. Choose an authentication method.
   * [Access Key](/docs/manage/security/access-keys/). If you have a Sumo Logic access ID and key, click **Next**, enter the access ID and key, and click **Next**.
   * [Installation Token](/docs/manage/security/installation-tokens/). Enter the **Token String** you want to use to register the Collector in the input box.
1. Click **Finish** to complete the setup.
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Verify that you can see the Collector. Look for the name that is listed as Collector Name in the confirmation step of this procedure (the name can be customized under **Advanced Settings**). If a Collector with that name already exists, a suffix is appended to uniquely identify it. If you don’t see the collector, check the Error Codes list to help troubleshoot.

</details>

<details>
<summary>Install Using the Command-Line Installer</summary>

1. Add execution permissions to the downloaded Collector file (.sh):
 ```bash
 chmod +x SumoCollector.sh
 ```
2. Run the script with the parameters that you want to configure. See [Parameters for the Command Line Installer](/docs/send-data/installed-collectors/collector-installation-reference/parameters-command-line-installer) for a description of the parameters. By default, the Collector will be installed in either /opt/SumoCollector or /usr/local/SumoCollector.

**Examples**

```bash title="Using an Installation Token"
sudo ./SumoCollector.sh -q -Vsumo.token_and_url=<installationToken> -Vsources=<absolute_filepath>
```

```bash title="Using access ID and access key"
sudo ./SumoCollector.sh -q -Vsumo.accessid=<accessId> -Vsumo.accesskey=<accessKey> -Vsources=<absolute_filepath>
```

```bash title="Adding proxy settings"
sudo ./SumoCollector.sh -q -Vsumo.accessid=<accessId> -Vsumo.accesskey=<accessKey> -Vsources=<absolute_filepath> -Vproxy.host=<proxyHost> -Vproxy.port=<proxyPort>
```

```bash title="Including syncSources and a customized Collector name"
sudo ./SumoCollector.sh -q -Vsumo.accessid=<accessId> -Vsumo.accesskey=<accessKey> -VsyncSources=<absolute_filepath> -Vcollector.name=<name>
```

</details>

<details>
<summary>Install Using the RPM or Debian Package</summary>

You can use the RPM or Debian package to install a Collector on a Linux 64-bit system.

1. Install the Collector using the downloaded installation package.
   * For the RPM package, use the command:
    ```bash
    sudo rpm -i SumoCollector-19.XXX-XX.x86_64.rpm
    ```
   * For the Debian package, use the command:
    ```bash
    sudo dpkg -i SumoCollector-19.XXX-XX.x86_64.deb
    ```

   The RPM and Debian packages install the collector in the /opt/SumoCollector directory.  By default, the Collector is installed as a system service, but not yet started.
2. Configure the Collector user.properties file in the /opt/SumoCollector/config/ directory. The Collector uses the settings defined in user.properties to register and start. See [user.properties](/docs/send-data/installed-collectors/collector-installation-reference/user-properties) for a full list of all the supported parameters.
   * To use an access key, provide the accessid and accesskey parameters. For example:
    ```bash
    name = <collectorName>
    accessid = <accessId>
    accesskey = <accessKey>
    ```
   * To use an installation token, provide the authentication parameters token and url. To use these two parameters you'll need to manually base64 decode the **Token String**. Once decoded, you'll have a string with a token and a URL. For example, the following decoded **Token String**: `sumoxxxxxxxxxxxxxxxxxxxxxxxxxxxxhttps://collectors.sumologic.com` would be used as:
    ```bash
    name = <collectorName>
    url=https://collectors.sumologic.com
    token=SUMOXXXXXXXXXXXXXXXXXXXXXXXXXXXX
    ```

:::note
* Starting with collector 19.170+, the installation directory is secured to users belonging to the `sumologic_collector` group.
* Modifying user.properties may require sudo privileges. For more information, see [Enhanced File System Security for Installed Collectors](/docs/send-data/installed-collectors/collector-installation-reference/enhanced-file-system-security-installed-collectors).
:::

3. (Optional) Provide a JSON Source information. You can pass all Source settings in a UTF-8 encoded JSON file. If you're using a JSON file, you need to provide the file before starting the Collector. See [Using JSON to configure Sources](/docs/send-data/use-json-configure-sources). Alternatively, you can configure Sources at any time by using the Sumo Logic web app. See [Sources](/docs/send-data/choose-collector-source).
4. (Optional) Set the run a user for the Collector if you want the Collector to run as a user other than root. See [run as for a Collector](/docs/send-data/installed-collectors/collector-installation-reference/set-run-as-user-for-collector).
5. (Optional on Collector version 19.253-3+ in the Fed deployment) Enable FIPS 140-2 compliant Java Cryptography Extension (JCE) to encrypt your data to Sumo Logic's Fed deployment in US1 only. FIPS mode is not supported for any other deployment. If you are unsure whether you are on the Fed deployment, check our deployments. To enable, locate and run the script `configureFipsMode.sh` contained in Collector's installation directory under `/script`:
 ```bash
 $ sh ./script/configureFipsMode.sh
 ```
6. Start the Collector using the following command.
 ```bash
 sudo service collector start
 ```

</details>


<details>
<summary>Install using the Binary Package</summary>

1. Install the version of JRE you want to use from the following location. (The collector requires Java 8 or higher). The binary installation process does not include JRE installation.
[https://docs.aws.amazon.com/corretto/latest/corretto-8-ug/downloads-list.html](https://docs.aws.amazon.com/corretto/latest/corretto-8-ug/downloads-list.html)
2. Check the version of Java is 8 or higher:
 ```bash
 java -version
 ```
3. Untar the downloaded binary file inside your desired destination directory to create a subdirectory named `sumocollector`:
 ```bash
 tar -xvf SumoCollector_unix_XXX.tar.gz
 ```
4. Copy the platform-specific wrapper file to the **sumocollector** directory:
 ```bash
 cp tanuki/wrapper-<platform>
 ```
5. Make the **wrapper**, **collector**, and **script** directory files executable:
 ```bash
 chmod ug+x wrapper-<platform>
 chmod ug+x collector
 chmod ug+x script/*
 ```
6. Configure the Collector  user.properties file in the /opt/SumoCollector/config/ directory. The Collector uses the settings defined in user.properties to register and start. See [user.properties](/docs/send-data/installed-collectors/collector-installation-reference/user-properties) for a full list of all the supported parameters. To use an access key, provide the accessid and accesskey parameters. For example:
 ```bash
 name = <collectorName>
 accessid = <accessId>
 accesskey = <accessKey>
 wrapper.java.command = java
 ```
To use an installation token, provide the authentication parameters token and url. To use these two parameters you'll need to manually base64 decode the **Token String**. Once decoded you'll have a string with a token and a URL.
For example, the following decoded **Token String**:
`SUMOXXXXXXXXXXXXXXXXXXXXXXXXXXXXhttps://collectors.sumologic.com`
would be used as:
 ```bash
 name = <collectorName>
 url=https://collectors.sumologic.com
 token=SUMOXXXXXXXXXXXXXXXXXXXXXXXXXXXX
 wrapper.java.command = java
 ```
7. Set access control for files under the **sumocollector** directory:
```bash
sudo script/secureFiles.sh
```
8. (Optional) Provide JSON Source information.
You can pass all Source settings in a UTF-8 encoded JSON file. If you're using a JSON file, you need to provide the file before starting the Collector. See [Using JSON to configure Sources](/docs/send-data/use-json-configure-sources).
Alternatively, you can configure sources at any time by using the Sumo Logic web app. See [Sources](/docs/send-data/choose-collector-source).
9. (Optional) Set the run as user for the Collector if you want the Collector to run as a user other than root. See [run as for a Collector](/docs/send-data/installed-collectors/collector-installation-reference/set-run-as-user-for-collector).
10. (Optional on Collector version 19.253-3+) Enable FIPS 140-2 compliant Java Cryptography Extension (JCE) to encrypt your data. Once enabled, the Collector version cannot be downgraded below version 19.253-3. To enable, locate and run the script **configureFipsMode.sh** contained in Collector's installation directory under **/script**:
 ```bash
 $ sh ./script/configureFipsMode.sh
 ```
11. Install the Collector as a service.
Use the following command to install the Collector as a service that is started when the machine starts.
 ```bash
 sudo ./collector install
 ```
12. Start the Collector service.
Use the following command to start the collector service.
 ```bash
 sudo ./collector start
 ```
13. Verify that you can see the collector. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 

</details>

You can build a Collector into a Linux machine image such as an Amazon AMI or VMware image.

After installing Collectors, you can configure Sources from Sumo Logic or by providing the Source settings in a JSON file. If you're using a UTF-8 encoded JSON file, you need to provide the file before starting the collector. The JSON file needs to be UTF-8 encoded.

### Uninstalling the collector

Uninstalling a collector requires the following two steps:

1. **Uninstall the collector from the Linux system using any of these methods**:

<details>
<summary>Uninstall using the UI Installer</summary>

1. On your system, in the Applications folder, find the Sumo Logic Collector folder.
2. Double-click the file Sumo Logic Collector Uninstaller.
3. If prompted, select your language and click **OK**.
4. Enter the user name and password for the system.
5. When the Sumo Logic Collector Uninstall wizard is displayed, click **Next** to remove the collector.
6. When the success message is displayed, click **Finish**.

</details>

<details>
<summary>Uninstall using the Command Line</summary>

1. In a terminal prompt, change the directory to the collector installation directory. By default, the collector will be installed in either /opt/SumoCollector or /usr/local/SumoCollector.
```bash
cd /usr/local/SumoCollector
```
1. Run the uninstall binary with the -q option. The -q option executes the command without presenting additional prompts.
```bash
sudo ./uninstall -q
```

</details>

<details>
<summary>Uninstall using the RPM/Debian packages</summary>

For the RPM package, use the command:
```bash
sudo rpm -e SumoCollector
```
For the Debian package, use the command:
```bash
sudo dpkg -r SumoCollector
```

</details>

<details>
<summary>Uninstall using the binary package</summary>

1. Uninstall the collector service.
```bash
sudo <Collector Installation Directory>/collector remove
```
2. Remove the collector installation directory.
```bash
sudo rm -rf <Collector Installation Directory>
```
3. (Optional) On some distributions, for instance, Ubuntu, you may need to re-synchronize the daemon setting before installing the collector again.
```bash
sudo systemctl daemon-reload
```

</details>


2. **Remove the collector from Sumo Logic**:
   1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
   2. Find the collector you want to remove, and click **Delete**.
   3. When the Confirm dialog displays, click **OK**.

A success message is displayed and the collector is removed from the list.


## Installing the Linux app

Now that you have set up collection, install the Sumo Logic App for PCI Compliance for Linux to use the preconfigured searches and Dashboards that provide insight into your data.

import AppInstall2 from '../../reuse/apps/app-install-v2.md';

<AppInstall2/>

## Viewing Linux Security Monitoring dashboards

import ViewDashboards from '../../reuse/apps/view-dashboards.md';

<ViewDashboards/>

### Security Monitoring - Overview

The **Security Monitoring - Overview** dashboard provides an overview of security statistics relevant for Linux systems. It presents information about successful and failed logins, root login successes and failures, user accounts created and deleted, sudo attempts and total Services.

**Use case:** Use this dashboard to monitor administrative actions (create, delete users) performed by end users, ensure proper services are running on all systems, detect attempts to change the system time, and verify that critical systems are up and running.You can also monitor excessive failed login attempts to detect attempts to break into the system.

<img src={useBaseUrl('img/integrations/cloud-security-monitoring-analytics/Linux-Security-Monitoring-Overview.png')} alt="Linux Security dashboards" />

### Security Analytics - Login Activity

The **Security Analytics - Login Activity** dashboard tracks login activity. It provides information about failed and successful user logins, and failed and successful root logins.

**Use case:** Use this dashboard to monitor access to the linux computing environment. You can monitor failed and successful user logins.

<img src={useBaseUrl('img/integrations/cloud-security-monitoring-analytics/Linux-Security-Analytics-Login-Activity.png')} alt="Linux Security dashboards" />

### Security Analytics - Privileged Activity

The **Security Analytics - Privileged Activity** dashboard provides information about total sudo attempts, failed sudo attempts, the top 10 users and hosts that have issued sudo attempts, recent sudo attempts, and sudo attempts over time.

**Use case:** Use this dashboard to monitor successful and failed access attempts to systems, especially with administrative privileges. It also helps monitor actions performed by users with administrative privileges.

<img src={useBaseUrl('img/integrations/cloud-security-monitoring-analytics/Linux-Security-Analytics-Privileged-Activity.png')} alt="Linux Security dashboards" />

### Security Monitoring - User, Service, and System Monitoring

The **Security Monitoring - User, Service, and System Monitoring** dashboard provides information about total sudo attempts, failed sudo attempts, the top 10 users and hosts that have issued sudo attempts, recent sudo attempts, and sudo attempts over time.

**Use case:** Use this dashboard to monitor accounts created and deleted. It also helps monitor service usage and other system activity.

<img src={useBaseUrl('img/integrations/cloud-security-monitoring-analytics/Linux-Security-Analytics-User-Service-and-System-Monitoring.png')} alt="Linux Security dashboards" />

## Upgrade/Downgrade the Linux app (optional)

import AppUpdate from '../../reuse/apps/app-update.md';

<AppUpdate/>

## Uninstalling the Linux app (optional)

import AppUninstall from '../../reuse/apps/app-uninstall.md';

<AppUninstall/>
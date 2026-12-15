---
id: set-run-as-user-for-collector
title: Set the Run As User for a Collector
description: If you are using the command line installer to install a Collector, you can specify the user under whose account the Collector will run.
---



By default, the collector runs as the root user (Administrator on Windows). If you're using the command line installer to install a collector, you can specify the`-VrunAs.username=[username] `and `-VwinRunAs.password=[password]` parameters to change the Run As user. See [Parameters for the Command Line Installer](parameters-command-line-installer.md) for a full list of supported parameters.

If you're using the [RPM/Debian or binary package to install the Collector](../linux.md), or would like to change the Run As user after installation, follow this procedure to change the Run As user. 

1. Change the collector installation directory owner to the desired user name.

    ```bash
    sudo chown -R username /opt/SumoCollector
    ```

1. Navigate to the collector installation directory.

    ```bash
    cd /opt/SumoCollector
    ```

1. Remove the collector service, which was installed under the root user.

    ```bash
    sudo ./collector remove
    ```

1. Set the collector `RUN_AS_USER` in the collector executable to the desired user name.

    ```bash
    sed -i "s:#RUN_AS_USER=:RUN_AS_USER=username:" collector
    ```

1. Install the collector service.

    ```bash
    sudo ./collector install
    ```

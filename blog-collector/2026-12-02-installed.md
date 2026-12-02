---
title: Installed Collector Version 19.541-5
image: https://assets-www.sumologic.com/company-logos/_800x418_crop_center-center_82_none/SumoLogic_Preview_600x600.jpg?mtime=1617040082
keywords:
  - installed-collector
hide_table_of_contents: true
---

In this release, we fixed an issue where an installed collector with FIPS enabled stopped shortly after starting on hosts where `/tmp` is mounted `noexec`. The FIPS cryptography library added in **19.541-4** extracted its native libraries to `/tmp` and could not load them there.

The collector now extracts these libraries to the `bc-fips-native` folder in its install directory. To use a different folder, change the `-Dorg.bouncycastle.native.loader.install_dir` property in `config/wrapper.conf`.

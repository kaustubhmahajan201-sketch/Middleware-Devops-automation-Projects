# Oracle WebLogic Server Installation on Windows

A hands-on Windows lab walkthrough documenting Oracle WebLogic/Fusion Middleware installation, domain configuration, Node Manager startup, and a basic application/OHS validation.

## Project overview

This repository contains:
- A step-by-step installation and configuration guide.
- Screenshots captured during the lab.
- A short checklist for validating the installation.

**Environment shown in the source screenshots:** Windows running in Oracle VirtualBox.  
**Product/version:** Confirm the exact WebLogic/Fusion Middleware version from the installer used in your own lab before repeating these steps. The screenshots alone do not make every version/build label reliably readable.

## Repository contents

```text
weblogic-windows-installation/
├── README.md
├── INSTALLATION_GUIDE.md
└── screenshots/
    ├── step-01.png
    ├── step-02.png
    └── ...
```

## High-level workflow

1. Prepare the Windows lab and install a supported JDK.
2. Download the Oracle Fusion Middleware/WebLogic installer from Oracle.
3. Run the installer and choose the Middleware home.
4. Complete prerequisite checks and installation.
5. Launch the Configuration Wizard and create a WebLogic domain.
6. Configure the Administration Server and Node Manager.
7. Configure managed servers and clusters if required by the lab.
8. Finish domain configuration and start Node Manager.
9. Start the domain and verify the WebLogic Administration Console.
10. Validate the sample application and any configured OHS integration.

See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) for the detailed walkthrough and screenshot references.

## Important notes

- This is a **lab guide**, not a production installation standard.
- Use an Oracle-supported JDK/WebLogic combination. Check the certification matrix and release documentation for the exact versions you install.
- Use your own installation paths, hostnames, ports, and credentials. Do not copy passwords or private environment values into GitHub.
- Do not upload Oracle installer binaries, JDK installers, license-restricted files, domain credential files, boot identity files, keystores, or private keys.
- The screenshots are evidence of the lab workflow; they are not a substitute for checking the current Oracle documentation.

## Validation checklist

- [ ] JDK is installed and `JAVA_HOME` points to the intended JDK.
- [ ] WebLogic/Fusion Middleware installation completed successfully.
- [ ] Domain configuration completed without errors.
- [ ] Administration Server starts successfully.
- [ ] Node Manager is running and reachable on its configured listen address/port.
- [ ] Managed Server(s) start successfully, if configured.
- [ ] Administration Console opens in a browser.
- [ ] Application test page responds successfully.
- [ ] OHS integration is tested only if OHS was installed and configured.

## Author

**Kaustubh Mahajan**  
Middleware Administration | WebLogic | Apache Tomcat | Python | Ansible | DevOps Automation

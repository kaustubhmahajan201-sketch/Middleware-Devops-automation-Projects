# Installation and Domain Configuration Guide

## 1. Prepare the Windows lab

The source walkthrough was captured on a Windows virtual machine in Oracle VirtualBox.

Before installation:
- Confirm available disk space and memory for the Middleware installation.
- Install a JDK version certified for the exact WebLogic release.
- Set `JAVA_HOME` to the JDK installation directory.
- Add `%JAVA_HOME%\\bin` to the Windows `Path`.
- Open a new Command Prompt and verify:

```bat
java -version
echo %JAVA_HOME%
```

Do not assume that the JDK shown in an older screenshot is suitable for a different WebLogic release.

## 2. Download the installer

Download the required Oracle WebLogic/Fusion Middleware distribution from Oracle's official download page. Select the installer that matches the intended release and platform.

The screenshots show the Oracle download flow and the installer being launched (see `step-04.png` through `step-06.png`).

**Do not commit the installer binary to this repository.** Link to Oracle's official download page instead and follow its license and access terms.

## 3. Run the installer

1. Launch the installer using the method supplied for the downloaded distribution.
2. Review the welcome screen.
3. Select the Middleware home / installation location.
4. Select the installation type and required components.
5. Allow prerequisite checks to complete.
6. Review the installation summary.
7. Start the installation and wait for the completion screen.

Screenshot references: `step-06.png` to `step-09.png`.

Use a path appropriate to your machine. For example, a lab might use:

```text
C:\Oracle\Middleware
```

This is an example path only; it is not a required value.

## 4. Create a WebLogic domain

After the software installation, launch the Oracle Configuration Wizard.

1. Choose **Create a new domain**.
2. Select the required templates for your environment.
3. Choose the development or production mode based on the lab objective.
4. Select the supported JDK.
5. Configure the Administration Server name, listen address, and port.
6. Configure Node Manager.
7. Add managed servers if the lab requires them.
8. Create and assign a cluster if clustering is part of the exercise.
9. Review the configuration summary and create the domain.

Screenshot references: `step-09.png` to `step-15.png`.

The exact wizard pages and available templates depend on the WebLogic release and installed products. Keep a note of the values actually selected in your environment.

## 5. Start Node Manager

The source document includes a Node Manager startup section and a command-window screenshot (`step-16.png` and `step-17.png`).

For a domain-specific Node Manager, use the script created under your domain's `bin` directory when available. A typical Windows command is:

```bat
cd /d C:\path\to\your\domain\bin
startNodeManager.cmd
```

Replace the example path with the actual domain path. If Node Manager was installed/configured as a Windows service, check that service using **Services** or:

```bat
sc query
```

Confirm the configured listen address and port in `nodemanager.properties`. Do not assume the default port if you changed it during configuration.

## 6. Start and validate the domain

Start the Administration Server using the domain startup script:

```bat
cd /d C:\path\to\your\domain\bin
startWebLogic.cmd
```

Then:
- Review the console output and server log for startup errors.
- Open the Administration Console using the configured address and port, for example `http://localhost:7001/console` if those are the values configured in your lab.
- Start any configured Managed Servers.
- Check server state in the console.
- Open the deployed application URL and verify that the page responds.

The source document contains browser screenshots of a sample Student Management System page (`step-33.png` onward, if present). Use your actual application URL and deployment details.

## 7. OHS note

The original document contains an **OHS** heading and browser/application screenshots, but does not provide enough readable written detail to reproduce the OHS installation and configuration reliably.

Treat OHS as a separate follow-up lab:
- Record the exact OHS version and installation type.
- Document the HTTP server instance and listen port.
- Record the WebLogic proxy/plugin configuration.
- Test the application through OHS, not only directly through the Managed Server.
- Add sanitized configuration snippets and screenshots after validating them.

## 8. Troubleshooting checklist

| Symptom | First checks |
|---|---|
| Installer cannot locate Java | Check `JAVA_HOME`, `Path`, and JDK/WebLogic compatibility. |
| Configuration Wizard fails | Review wizard logs, installation inventory, disk space, and selected templates. |
| Administration Server does not start | Check startup output, `AdminServer` logs, port conflicts, and Java options. |
| Node Manager is unreachable | Check service/process state, listen address, port, firewall, and `nodemanager.properties`. |
| Managed Server does not start | Check Node Manager connectivity, server log, machine assignment, and port conflicts. |
| Application does not load | Check deployment state, application logs, context root, and network path. |

## 9. Security and GitHub hygiene

Before publishing:
- Remove passwords, tokens, private keys, keystores, and boot identity files.
- Mask internal IP addresses and hostnames if they are sensitive.
- Do not include production configuration or customer/application data.
- Do not upload Oracle/JDK installation binaries.
- Keep screenshots focused on the installation process and avoid exposing credentials.

## Source walkthrough

The screenshots in `screenshots/` are extracted from the original 18-page Word walkthrough and kept as separate files for easier viewing in GitHub. The written instructions above clarify the visible workflow; values that were not legible or not documented in the source are intentionally left as environment-specific.

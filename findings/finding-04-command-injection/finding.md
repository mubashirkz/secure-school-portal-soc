# Finding 04: OS Command Injection

## 1. Finding ID
F-04

## 2. Title
OS Command Injection in DVWA Command Injection Module

## 3. Severity
**High (Provisional)**

An unauthenticated or authenticated attacker, depending on the application's access controls, may be able to execute operating-system commands through unsanitized application input. Testing confirmed command execution in the local DVWA lab.

## 4. Affected Asset
- Application: Damn Vulnerable Web Application (DVWA)
- Affected module: `/vulnerabilities/exec/`
- Environment: Local Docker-based security assessment lab
- DVWA security level: Low

## 5. Description
The Command Injection module accepts an IP address and uses it in an operating-system ping operation.

Testing demonstrated that shell command separators can be supplied with the IP address input. The application executed additional operating-system commands instead of treating the entire input as a single IP address.

The harmless commands `id` and `whoami` were executed successfully. Their output identified the execution account as `www-data`.

## 6. Steps to Reproduce
1. Open the DVWA Command Injection module.
2. Submit `127.0.0.1` to establish a normal ping baseline.
3. Submit `127.0.0.1; id`.
4. Observe the additional UID/GID information in the response.
5. Submit `127.0.0.1; whoami`.
6. Observe the output `www-data`.

## 7. Evidence
- `evidence/finding-04-command-injection/Finding-04-Command-Injection.PNG` — screenshot showing the successful command injection test.
- `evidence/finding-04-command-injection/poc-execution.txt` — saved output confirming both automated tests.
- `poc/command_injection_poc.py` — Python script used to reproduce the vulnerability using harmless commands.

## 8. Impact
Successful command injection may allow an attacker to execute operating-system commands with the privileges of the web-server process.

In this assessment, execution was confirmed under the `www-data` account. The tests did not attempt privilege escalation, persistence, or access to unrelated files or systems.

## 9. Recommendations
- Avoid passing user-controlled input directly to shell commands.
- Replace shell-based ping execution with a safe networking library where practical.
- Validate IP addresses using a strict IP-address parser.
- If an operating-system command is unavoidable, use argument arrays rather than shell interpretation.
- Apply least-privilege permissions to the web-server account.
- Review application logs for suspicious command separators and unexpected command output.

## 10. Classification
- CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection').
- OWASP Top 10 2021: A03 - Injection.

## 11. Assessment Status
**Confirmed.** Two harmless operating-system commands (`id` and `whoami`) were successfully executed through the DVWA Command Injection module in the local assessment lab.

Severity is provisional and should be reviewed against the actual deployment context.

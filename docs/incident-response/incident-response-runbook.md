# Incident Response Runbook
## Secure School Portal SOC

**Project:** Secure the School Portal
**Client:** Ezitech
**Prepared by:** Mubashir Ahmad
**Environment:** DVWA Security Lab
**Version:** 1.1
**Status:** Updated after tabletop exercise

---

## 1. Purpose

This runbook provides clear instructions for responding to three major attack types identified during the vulnerability assessment and detection engineering tasks.

It is designed to help SOC analysts identify suspicious activity, investigate alerts, contain threats, remove the cause of an incident, and restore normal operations.

## 2. Scope

This runbook covers the following attack vectors:

1. SQL Injection
2. Command Injection
3. Malicious PHP File Upload

The procedures apply to the authorized school portal security lab.

## 3. Incident Response Process

Every incident follows four main stages:

1. **Detection:** Identify suspicious activity through alerts and log analysis.
2. **Containment:** Limit the impact and prevent further malicious activity.
3. **Eradication:** Remove malicious files, unauthorized changes, or the underlying vulnerability.
4. **Recovery:** Restore normal operations and verify that the system is secure.

Before taking action, analysts should record the alert time, source IP address, affected endpoint, and relevant log evidence.

### 3.1 Investigation and Log Correlation

1. Review the original alert and identify the detection rule that triggered it.
2. Search Apache access logs for the suspicious request and record its timestamp, source IP, endpoint, HTTP method, and response status.
3. Check application logs for errors, unusual activity, or unexpected application behavior.
4. Review database logs, where available, for suspicious queries or unauthorized data access.
5. Correlate timestamps across available logs to build a clearer incident timeline.
6. Investigate source IP addresses carefully. In Docker environments, an address such as `172.18.0.1` may represent a network gateway rather than the original client.
7. Do not confirm successful exploitation based only on an HTTP response status. Record what the available evidence actually proves and identify any missing information.

If database or application logs are unavailable, document this as an investigation limitation and escalate when necessary.

### 3.2 Recovery Verification Checklist

Before closing an incident, the SOC analyst and system administrator should:

1. Confirm that the corrective changes have been deployed.
2. Retest the affected endpoint in an authorized test environment.
3. Verify that the original attack technique no longer succeeds.
4. Confirm that normal application functionality still works.
5. Review Apache, application, and database logs for repeated suspicious activity.
6. Confirm that no known malicious files, processes, or unauthorized changes remain.
7. Record the test results, remaining limitations, and administrator approval.
8. Close the incident only after the recovery checks have passed. If checks fail, keep the incident open and investigate further.

**Important:** If a required log source or verification test is unavailable, document the limitation rather than claiming that recovery is fully verified.

---

## 4. Incident Response: SQL Injection

**Severity:** High
**Detection Rule:** `detect_sql_injection.yml`
**Affected Endpoint:** `/vulnerabilities/sqli/`

### 4.1 Detection

1. Monitor Elasticsearch alerts for SQL injection activity.
2. Review Apache access logs for requests to `/vulnerabilities/sqli/`.
3. Look for suspicious SQL patterns, including `' OR '1'='1` and encoded variations.
4. Record the source IP, timestamp, requested URL, and HTTP response.
5. Determine whether the activity is authorized security testing or suspicious behavior.

### 4.2 Containment

1. Notify the SOC team or responsible security administrator.
2. If malicious activity is ongoing, temporarily restrict access to the affected endpoint.
3. Block the suspicious source IP when justified by investigation.
4. Preserve relevant logs and evidence before making changes.
5. Avoid deleting evidence during containment.

### 4.3 Eradication

1. Identify the vulnerable SQL query in the application.
2. Replace unsafe query construction with parameterized queries.
3. Validate and safely handle user input.
4. Review database permissions and restrict unnecessary privileges.
5. Check for unauthorized database changes.

### 4.4 Recovery

1. Deploy the corrected application code.
2. Test the SQL injection vulnerability in an authorized test environment.
3. Confirm normal application functionality.
4. Monitor Apache logs and Elasticsearch alerts for repeated attempts.
5. Document the incident and recovery results.
6. Complete the Recovery Verification Checklist in Section 3.2 before closing the incident.

---

## 5. Incident Response: Command Injection

**Severity:** Medium
**Detection Rule:** `detect_command_injection.yml`
**Affected Endpoint:** `/vulnerabilities/exec/`

### 5.1 Detection

1. Monitor Elasticsearch for POST requests to `/vulnerabilities/exec/`.
2. Review the corresponding Apache access logs.
3. Identify the source IP, timestamp, HTTP method, and response status.
4. Correlate the event with application logs and operating system activity where available.
5. Investigate whether the request was part of authorized testing.

**Detection limitation:** Standard Apache access logs do not capture POST request bodies. Therefore, this Sigma rule identifies endpoint access rather than confirming that a malicious command was executed.

### 5.2 Containment

1. Notify the SOC team and system administrator.
2. Temporarily disable or restrict the affected endpoint if active exploitation is suspected.
3. Restrict suspicious source IP addresses when appropriate.
4. If command execution is confirmed, isolate the affected system from the network when necessary.
5. Preserve relevant application and system logs.

### 5.3 Eradication

1. Identify the vulnerable application code responsible for command execution.
2. Remove unsafe use of operating system command execution functions.
3. Use safe application libraries instead of constructing shell commands from user input.
4. Apply strict input validation and allowlisting where necessary.
5. Check for unauthorized files, processes, accounts, or system changes.

### 5.4 Recovery

1. Deploy the corrected application.
2. Verify that unauthorized command execution is no longer possible.
3. Test normal application functionality.
4. Monitor endpoint access and relevant system activity.
5. Document the incident and recovery results.
6. Complete the Recovery Verification Checklist in Section 3.2 before closing the incident.

---

## 6. Incident Response: Malicious PHP File Upload

**Severity:** Medium
**Detection Rule:** `detect_file_upload.yml`
**Affected Directory:** `/hackable/uploads/`

### 6.1 Detection

1. Monitor Elasticsearch for requests accessing PHP files under `/hackable/uploads/`.
2. Review Apache access logs for suspicious GET requests.
3. Record the source IP, requested filename, timestamp, and HTTP response.
4. Identify whether the PHP file was uploaded through an authorized or unauthorized process.
5. Investigate whether the uploaded file was executed.

**Detection limitation:** The current Sigma rule detects requests accessing uploaded PHP files. It does not independently detect the original file upload event.

### 6.2 Containment

1. Notify the SOC team and application administrator.
2. Restrict access to the suspicious uploaded file.
3. If active exploitation is suspected, temporarily disable access to the upload directory.
4. Preserve the suspicious file and relevant logs for investigation.
5. Isolate the affected system if evidence indicates broader compromise.

### 6.3 Eradication

1. Identify and inspect the suspicious uploaded file.
2. Preserve a forensic copy and calculate its SHA-256 hash before removal.
3. Remove the malicious file after evidence preservation and authorization.
4. Disable script execution within the upload directory.
5. Review upload validation, file type restrictions, and storage permissions.
6. Check for additional malicious files or unauthorized changes.

### 6.4 Recovery

1. Restore legitimate application functionality.
2. Verify that uploaded files cannot execute server-side scripts.
3. Test the upload functionality using harmless test files.
4. Monitor the upload directory and Apache access logs.
5. Document the incident and recovery results.
6. Complete the Recovery Verification Checklist in Section 3.2 before closing the incident.

---

## 7. Incident Documentation and Escalation

For every confirmed or suspected incident, record:

| Information | Description |
|---|---|
| Incident ID | Unique incident reference |
| Detection time | Date and time of the alert |
| Source IP | Origin of suspicious activity |
| Attack type | SQL injection, command injection, or file upload |
| Affected endpoint | Targeted application endpoint |
| Severity | High, Medium, or Low |
| Evidence | Relevant logs and screenshots |
| Actions taken | Detection, containment, eradication, recovery |
| Final status | Open, Investigating, Contained, or Closed |

Escalate incidents to the system administrator when:

- Successful exploitation is suspected or confirmed.
- Unauthorized database or operating system changes are discovered.
- Malicious files are identified.
- The incident affects application availability or data confidentiality.

### 7.1 Escalation and Communication Procedure

1. The SOC analyst records the alert and performs the initial investigation.
2. If suspicious activity is confirmed or serious impact is suspected, notify the incident lead.
3. Contact the system administrator when containment, application changes, or system isolation may be required.
4. Share the incident ID, attack type, severity, affected endpoint, available evidence, and investigation findings.
5. Clearly explain what is confirmed, what is suspected, and what still needs investigation.
6. Record who was notified, when they were contacted, and what actions were agreed upon.
7. Keep the incident lead informed until recovery has been verified and the incident is ready for closure.

**Communication rule:** Do not report a suspected attack as a confirmed compromise without supporting evidence.

---

## 8. Evidence Handling

1. Record the original alert, incident time, source IP, affected endpoint, and detection rule.
2. Preserve relevant Apache, application, and database logs before making system changes.
3. Keep original evidence unchanged. Perform analysis using copies whenever possible.
4. Capture screenshots of important investigation results and record their timestamps.
5. For suspicious files, preserve a forensic copy and calculate its SHA-256 hash before removal.
6. Store evidence in the project's designated evidence directory with clear filenames.
7. Restrict access to sensitive evidence and maintain a record of who collected or handled it.
8. Document all containment, eradication, and recovery actions.

Do not expose passwords, API keys, session tokens, or other sensitive information in reports.

**Important:** Evidence preservation must not unnecessarily delay urgent containment when there is an immediate risk to systems or data. Record any emergency actions taken.

---

## 9. Runbook Review

This runbook should be reviewed after each tabletop exercise or real incident.

Improvements should be documented and incorporated into future versions.

---

## 10. Version History

| Version | Date | Changes |
|---|---|---|
| 1.0 | 02 December 2026 | Initial incident response runbook covering SQL injection, command injection, and malicious PHP file upload. |
| 1.1 | 02 December 2026 | Improved log correlation, evidence preservation, incident escalation, and recovery verification based on tabletop exercise findings. |

**Prepared by:** Mubashir Ahmad
**Project:** Secure School Portal SOC
**Client:** Ezitech
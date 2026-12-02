# Tabletop Exercise Log
## SQL Injection Incident Simulation

**Project:** Secure School Portal SOC
**Client:** Ezitech
**Prepared by:** Mubashir Ahmad
**Exercise Type:** Tabletop Simulation
**Scenario:** SQL Injection Attack
**Severity:** High
**Status:** Completed
**Environment:** DVWA Security Lab

---

## 1. Exercise Objectives

The purpose of this exercise is to evaluate how effectively the SOC team can respond to a simulated SQL injection incident.

The exercise will test:

- Alert identification and investigation.
- Incident severity assessment.
- Evidence collection and preservation.
- Threat containment.
- Vulnerability eradication.
- Application recovery.
- Incident documentation and communication.

## 2. Incident Scenario

A suspicious HTTP request targeting the DVWA SQL injection endpoint is recorded in the Apache access logs.

The request contains a SQL injection pattern:

`' OR '1'='1`

The Sigma rule `detect_sql_injection.yml` identifies the suspicious activity and generates a high-severity detection.

The SOC analyst receives the alert and begins investigating.

**Important:** This is a simulated tabletop exercise. No real attacker or production system is involved.

## 3. Exercise Participants

| Role | Responsibility |
|---|---|
| SOC Analyst | Investigates the alert and coordinates the response |
| System Administrator | Assists with containment and recovery |
| Incident Lead | Oversees decisions and incident documentation |

For this lab exercise, the intern performs the SOC analyst role and documents the expected actions of the other roles.

---

## 4. Incident Timeline

*Completed — All incident response stages documented through tabletop simulation.*

| Stage | Event | Action Taken | Result |
|---|---|---|---|
| Detection | SQL Injection request Identified | Reviewed Apache logs and matched the encoded payload against detect_sql_injection.yml | Suspicious request identified successfully |
| Investigation | Suspicious SQL injection payload identified | Reviewed the source IP, timestamp, endpoint, HTTP response, and matching Sigma detection condition | Alert validated as suspicious activity; no confirmed database compromise established |
| Containment | Suspicious SQL injection activity identified | Preserved logs, recommended temporary endpoint restriction, and notified the administrator | Immediate response actions defined; evidence retained |
| Eradication | SQL injection vulnerability confirmed in the scenario | Recommended parameterized queries, input validation, and database permission review | Remediation actions identified; vulnerability removal pending implementation |
| Recovery | Application recovery verification | Recommended application testing, SQL injection retesting, and continued log monitoring | Recovery verification plan established; final validation pending |

---

## 5. Exercise Findings

*The following findings were identified during the tabletop simulation.*

### What went well
- The SQL injection detection rule successfully matched the suspicious encoded payload.
- Apache access logs provided useful evidence, including the source IP, timestamp, endpoint, and HTTP response.
- The incident response process followed all four stages: detection, containment, eradication, and recovery.
- Evidence preservation was included before containment actions.

### What needs improvement
- The current detection depends on Apache access logs and does not confirm successful database exploitation.
- Additional database and application logs are needed to understand the full impact of an SQL injection attempt.
- The source IP address should be investigated further because it may represent a Docker network gateway rather than the original client.
- Recovery requires documented retesting to confirm that the vulnerability has been fixed.

### Lessons learned
- Detecting suspicious activity is only the first step; analysts must investigate before confirming an incident.
- Preserving evidence is important before taking containment actions.
- Effective incident response requires coordination between SOC analysts and system administrators.
- Detection rules should be improved continuously to provide better visibility into attacks.

---

## 6. Recommended Improvements

1. Improve SQL injection detection by correlating Apache access logs with database and application logs.
2. Add monitoring for suspicious database queries and unauthorized data access.
3. Investigate source IP addresses to distinguish Docker network gateways from actual client addresses.
4. Develop a clear evidence preservation and incident escalation procedure.
5. Perform security retesting after remediation to verify that vulnerabilities are resolved.
6. Review and update Sigma detection rules based on lessons learned.

## 7. Exercise Conclusion

The SQL injection tabletop exercise demonstrated how the SOC analyst can identify and investigate suspicious activity using Apache access logs and Sigma detection rules.

The exercise covered detection, investigation, containment, eradication, and recovery. It also highlighted important limitations, including the lack of database-level visibility and the inability of HTTP access logs alone to confirm successful exploitation.

The exercise identified improvements in log correlation, evidence preservation, incident escalation, and recovery validation.

The findings will be used to improve the incident response runbook and strengthen the school's portal security monitoring.

**Exercise outcome:** Completed — improvements identified and documented.

**Prepared by:** Mubashir Ahmad
**Project:** Secure School Portal SOC
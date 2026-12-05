# Executive Security Report
## Bright Future School – Secure School Portal

**Prepared for:** Ezitech / Bright Future School  
**Prepared by:** Mubashir Ahmad  
**Project:** Secure School Portal SOC  
**Assessment Environment:** Isolated DVWA Security Lab  
**Report Date:** 5 December 2026  
**Report Status:** Draft – Deployment and Final Handover Pending

---

## 1. Executive Summary

This report presents the security assessment and detection engineering work completed for the Bright Future School portal security project.

The assessment identified five confirmed vulnerabilities in the intentionally vulnerable Damn Vulnerable Web Application (DVWA) environment. These weaknesses demonstrate potential risks involving unauthorized database access, local file disclosure, exposure of database credentials, operating-system command execution, and execution of uploaded PHP files.

Three Sigma detection rules were developed and tested using Apache access logs and Elasticsearch. All three rules successfully matched their intended test events. An incident response runbook and a SQL Injection tabletop exercise were also developed to establish procedures for investigating and responding to security incidents.

The assessment demonstrates practical security weaknesses and the value of combining vulnerability management, detection engineering, and incident response.

**Important scope limitation:** Testing was performed against an isolated DVWA lab at Low security level. The findings demonstrate weaknesses in that lab configuration and do not establish that the actual production Bright Future School portal contains the same vulnerabilities.

The hardened application and SIEM deployment, final handover, and live demonstration remain pending.

## 2. Assessment Scope and Objectives

### 2.1 Objectives

The project aimed to:

- Identify security vulnerabilities in the school portal lab.
- Demonstrate selected vulnerabilities using controlled proof-of-concept tests.
- Develop Sigma detection rules for three major attack vectors.
- Validate detection rules using Elasticsearch.
- Establish incident response procedures.
- Prepare executive reporting and final system handover.

### 2.2 Environment

| Component | Details |
|---|---|
| Application | Damn Vulnerable Web Application (DVWA) |
| Deployment | Local Docker environment |
| Operating environment | Ubuntu VirtualBox lab |
| Web server | Apache |
| SIEM/testing platform | Elasticsearch 8.18.0 |
| Detection format | Sigma |
| Detection validation | Sigma CLI |
| Log source | Apache access logs |
| PoC language | Python |

### 2.3 Assessment Limitations

- Testing was performed in an isolated lab.
- DVWA was configured at Low security level.
- The findings were not independently verified against a production school portal.
- Detection testing used a limited dataset of five selected Apache log records.
- Production deployment and monitoring have not yet been verified.

## 3. Vulnerability Assessment Results

Five vulnerabilities were successfully demonstrated during the assessment.

| ID | Vulnerability | Severity | Status |
|---|---|---|---|
| F-01 | SQL Injection | High | Confirmed |
| F-02 | Local File Inclusion | High (Provisional) | Confirmed |
| F-03 | Exposed Backup Configuration | High (Provisional) | Confirmed |
| F-04 | OS Command Injection | High (Provisional) | Confirmed |
| F-05 | Unrestricted PHP File Upload | High (Provisional) | Confirmed |

### 3.1 F-01 – SQL Injection

The application accepted a crafted SQL condition through its User ID field.

The test returned five database records instead of the single record returned during normal input testing.

**Business impact:** Unauthorized users could potentially retrieve records beyond their intended access, creating a risk to school information confidentiality.

**Recommended action:** Use parameterized SQL queries, server-side validation, and least-privilege database permissions.

### 3.2 F-02 – Local File Inclusion

The application accepted a local file path through its `page` parameter.

The assessment successfully retrieved the contents of `/etc/hostname`.

**Business impact:** Attackers could potentially access files available to the web server, which may expose internal application or system information.

**Recommended action:** Use a strict allowlist of permitted pages and prevent user-controlled paths from being passed directly to file inclusion functions.

### 3.3 F-03 – Exposed Backup Configuration

The Apache server allowed directory listing and unauthenticated access to `config.inc.php.bak`.

The backup file disclosed database connection details and a password value. The password was redacted in the evidence.

**Business impact:** Exposed credentials could be used in attempts to gain unauthorized database access, depending on database accessibility and account privileges.

**Recommended action:** Disable directory listing, remove public backup files, restrict configuration access, and rotate exposed credentials where applicable.

### 3.4 F-04 – OS Command Injection

The application accepted shell command separators through its command injection module.

The harmless commands `id` and `whoami` executed successfully under the `www-data` account.

**Business impact:** An attacker could potentially execute operating-system commands with the privileges of the web server, threatening application and server integrity.

**Recommended action:** Avoid shell-based execution where possible, use safe libraries, validate input, and enforce least-privilege permissions.

### 3.5 F-05 – Unrestricted PHP File Upload

The application accepted a PHP file and stored it in the web-accessible uploads directory.

A harmless PHP test file executed successfully when requested through its public URL.

**Business impact:** Uploaded executable scripts could potentially be used to execute unauthorized code on the application server.

**Recommended action:** Restrict approved file types, validate file contents, store uploads outside the web root where possible, and disable script execution in upload directories.

## 4. Executive Risk Register

The following register summarizes the five highest-priority risks identified during the assessment.

| Risk ID | Risk | Priority | Mitigation |
|---|---|---|---|
| R-01 | Unauthorized database record access through SQL Injection | High | Parameterized queries and least-privilege database access |
| R-02 | Exposure of local files through LFI | High – Provisional | Strict page allowlisting and controlled file access |
| R-03 | Database credential exposure through backup files | High – Provisional | Remove backups, restrict access, rotate exposed credentials |
| R-04 | Unauthorized operating-system command execution | High – Provisional | Avoid shell execution and enforce input validation |
| R-05 | Server-side execution through uploaded PHP files | High – Provisional | File validation and disabled script execution in upload directories |

**Risk assessment note:** Priorities are based on the demonstrated lab behaviour and potential business impact. Final production risk ratings require validation against the actual deployment, exposure, access controls, and business context.

## 5. Detection Engineering

Three Sigma detection rules were developed for the following attack behaviours:

| Detection rule | Detection coverage | Severity |
|---|---|---|
| `detect_sql_injection.yml` | Suspicious SQL injection requests | High |
| `detect_command_injection.yml` | POST requests to the command injection endpoint | Medium |
| `detect_file_upload.yml` | GET requests accessing PHP files in the uploads directory | Medium |

### 5.1 Testing Results

The rules were converted into Lucene queries and tested against records indexed in Elasticsearch 8.18.0.

| Detection | Matching Events | Result |
|---|---:|---|
| SQL Injection | 1 | PASS |
| Command Injection | 2 | PASS |
| PHP File Access | 1 | PASS |
| **Total** | **4** | **PASS** |

All three Sigma rules passed CLI validation:

- Rule errors: 0
- Condition errors: 0
- Validation issues: 0

### 5.2 Detection Improvements

The File Upload rule was tuned to detect GET requests accessing PHP files in the uploads directory instead of alerting on every upload POST request.

This reduced unnecessary alerts and focused detection on potentially dangerous uploaded PHP file access.

### 5.3 Detection Limitations

- The Command Injection rule identifies requests to the vulnerable endpoint but does not inspect POST request bodies.
- The File Upload rule detects subsequent PHP file access but does not inspect uploaded file contents.
- SQL Injection pattern matches do not independently prove successful exploitation.
- Testing was performed using a small, selected dataset.
- The rules require adaptation and further validation before production use.

## 6. Incident Response Capabilities

An incident response runbook was developed to guide analysts through four stages:

1. **Detection:** Identify suspicious activity through alerts and log analysis.
2. **Containment:** Limit the impact and prevent further malicious activity.
3. **Eradication:** Remove malicious files, unauthorized changes, and vulnerabilities.
4. **Recovery:** Restore normal operations and verify system security.

The runbook includes investigation and log correlation procedures using Apache access logs, application logs, and database logs where available.

### 6.1 Tabletop Exercise

A SQL Injection tabletop exercise was documented to evaluate the incident response process.

The exercise provides a structured way to discuss incident investigation, containment, recovery, and verification.

The exercise was conducted as a simulation in the DVWA lab environment. It should not be interpreted as proof of a production incident response team's operational readiness.

## 7. Recommendations and Improvement Roadmap

The following actions are recommended before the school portal is considered ready for production use.

### Immediate priorities

- Correct SQL injection vulnerabilities using parameterized queries.
- Restrict file inclusion to approved application pages.
- Remove exposed backup configuration files.
- Replace unsafe shell command execution.
- Prevent uploaded scripts from executing.

### Security monitoring

- Deploy and configure a suitable SIEM.
- Integrate application and web server logs.
- Adapt and validate Sigma detection rules.
- Establish alert review and escalation procedures.
- Monitor suspicious requests and uploaded file access.

### Operational security

- Apply least-privilege permissions.
- Rotate credentials exposed during assessment.
- Establish regular vulnerability assessments.
- Maintain backups and recovery procedures.
- Review incident response procedures periodically.

## 8. Overall Security Assessment

The assessment identified five confirmed vulnerabilities in the intentionally vulnerable DVWA lab and demonstrated three detection rules against selected Apache access log records.

The work establishes a foundation for vulnerability remediation, security monitoring, and incident response.

However, the current results do not demonstrate that a production school portal is secure or ready for deployment.

Production readiness requires successful remediation, security retesting, deployment verification, SIEM integration, and operational handover.

## 9. Project Deliverables

| Deliverable | Current status |
|---|---|
| Vulnerability assessment – five findings | Completed |
| Five proof-of-concept scripts/evidence | Completed |
| Three Sigma detection rules | Completed |
| Sigma testing and validation report | Completed |
| Incident response runbook | Completed |
| SQL Injection tabletop exercise log | Completed |
| Executive security report | Draft |
| Risk register | Included in report |
| Hardened application deployment | Pending |
| SIEM deployment | Pending |
| Final handover document | Pending |
| Final presentation and live demo | Pending |

## 10. Conclusion

This project demonstrates a practical SOC workflow covering vulnerability assessment, detection engineering, and incident response preparation.

The findings and supporting evidence identify important security weaknesses in the assessment environment and provide clear remediation recommendations.

The next stage is to complete the deployment, verify the hardened application and SIEM, prepare the handover documentation, and demonstrate the final system to the client.

---

**Prepared by:** Mubashir Ahmad  
**Project:** Secure the School Portal – Detection, Response, and Handover  
**Client:** Ezitech / Bright Future School

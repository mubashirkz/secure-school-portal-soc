
# Secure the School Portal — Detection, Response, and Handover

**Client:** Ezitech

**Project:** Secure the School Portal

**Author:** Mubashir Ahmad

**Status:** Task 2 — Vulnerability Assessment Completed; Detection Engineering Pending

## 1. Project Overview

This project focuses on securing a fictional school web portal for Bright Future School through practical Security Operations Center (SOC) activities.

The project simulates how a security analyst identifies risks, assesses web application vulnerabilities, monitors suspicious activity, develops detection rules, and responds to security incidents.

The goal is to establish a monitored and controlled testing environment and progressively develop security controls, detection capabilities, incident response procedures, and handover documentation.

## 2. Project Objectives

- Identify security risks affecting authentication and student data access.
- Develop a threat model using the STRIDE methodology.
- Perform controlled web application vulnerability assessments.
- Establish a local lab with a vulnerable web application and SIEM.
- Develop Sigma detection rules for relevant attack techniques.
- Create incident response procedures and conduct a tabletop exercise.
- Document findings, recommendations, and security improvements.

## 3. Project Scope

The fictional Bright Future School portal is the scenario used throughout this project.

Authorized testing environments include:

- PortSwigger Web Security Academy labs.
- The local intentionally vulnerable DVWA application.
- The local Ubuntu and Docker lab environment.
- The locally deployed Elasticsearch service.

Testing against unauthorized production systems, real student data, or third-party infrastructure is outside the approved scope.

Refer to [Rules of Engagement](docs/rules-of-engagement.md) for the complete testing boundaries and restrictions.

## 4. Threat Model

The initial threat model focuses on two important areas:

- User authentication and session management.
- Access to student and teacher information.

The assessment uses STRIDE to identify potential security threats.

The following risks were initially identified and have been supplemented by findings from the vulnerability assessment.

| Risk | Assessment Status |
|---|---|
| SQL Injection | Confirmed in DVWA lab |
| Broken Authentication | Requires separate validation |
| Broken Access Control | Requires separate validation |
| Session Hijacking | Requires separate validation |
| Denial of Service | Requires separate validation |

These results apply to the isolated testing environment. They do not establish that the fictional school portal or a real production application contains the same vulnerabilities.

See [Threat Model](threat-model/threat-model.md) for the detailed analysis.

## 5. Lab Architecture

The project uses an Ubuntu virtual machine hosted through Oracle VirtualBox.

The local environment includes:

| Component | Technology |
|---|---|
| Virtualization | Oracle VirtualBox |
| Operating System | Ubuntu 26.04.1 LTS |
| Container Runtime | Docker Engine |
| Vulnerable Web Application | DVWA |
| SIEM Component | Elasticsearch 8.18.0 |
| Container Networking | Docker bridge network |
| Version Control | Git and GitHub |

DVWA and Elasticsearch run in the isolated local Docker environment.

**Lab endpoints:**

- DVWA: `http://127.0.0.1:8080`
- Elasticsearch: `http://127.0.0.1:9200`

The lab is intended for controlled security testing and demonstration purposes.

See [Lab Setup Guide](lab/README.md) for setup details.

## 1. Vulnerability Assessment — Task 2

Five findings have been documented and supported by evidence from the local DVWA environment.

| ID | Finding | CWE | Provisional Severity |
|---|---|---|---|
| F-01 | SQL Injection | CWE-89 | High |
| F-02 | Local File Inclusion | CWE-98 | High |
| F-03 | Exposed Backup Configuration File | CWE-530 | High |
| F-04 | OS Command Injection | CWE-78 | High |
| F-05 | Unrestricted PHP File Upload | CWE-434 | High |

Severity ratings are provisional and based on the demonstrated behavior in the intentionally vulnerable lab. They must not be interpreted as confirmed risk ratings for a production school portal.

### Finding documentation

Each finding includes a report describing the affected component, reproduction steps, impact, classification, remediation, and assessment limitations.

- [Finding 01 — SQL Injection](findings/finding-01-sql-injection/finding.md)
- [Finding 02 — Local File Inclusion](findings/finding-02-lfi/finding.md)
- [Finding 03 — Exposed Backup Configuration](findings/finding-03-exposed-backup-config/finding.md)
- [Finding 04 — OS Command Injection](findings/finding-04-command-injection/finding.md)
- [Finding 05 — Unrestricted PHP File Upload](findings/finding-05-file-upload/finding.md)

### Proof-of-concept scripts

The following scripts automate controlled verification of the findings:

- `poc/sql_injection_poc.py`
- `poc/lfi_poc.py`
- `poc/exposed_backup_config_poc.py`
- `poc/command_injection_poc.py`
- `poc/file_upload_poc.py`

The proof-of-concept scripts are intended for the authorized local lab only.

### Evidence

Screenshots and execution records are stored under:

- `evidence/finding-01-sql-injection/`
- `evidence/finding-02-lfi/`
- `evidence/finding-03-exposed-backup-config/`
- `evidence/finding-04-command-injection/`
- `evidence/finding-05-file-upload/`

Evidence includes screenshots, sanitized output, and PoC execution records where available.

## 2. Detection Engineering — Planned

The next phase will focus on converting observed attack behavior into security monitoring and detection capabilities.

Planned activities include:

- Reviewing actual DVWA and Apache access logs.
- Identifying observable HTTP requests and relevant parameters.
- Determining which events are recorded by default and which require additional logging.
- Developing Sigma rules for relevant attack techniques.
- Testing detection logic against representative lab events.
- Documenting detection coverage and limitations.

Apache access logs generally record request lines and query strings, but do not normally record POST request bodies. Additional logging may be needed to observe POST parameters such as command-injection inputs and file-upload details.

No detection rule should be considered validated until it has been tested against suitable log data.

## 3. Incident Response — Planned

The incident response phase will cover:

- Alert triage and initial validation.
- Investigation and evidence collection.
- Severity assessment and escalation.
- Containment and remediation recommendations.
- Incident documentation and lessons learned.

A tabletop exercise will be used to demonstrate the response process.

## 4. Repository Structure

```text
secure-school-portal-soc/
│
├── docs/
│   ├── architecture-decision-record.md
│   └── rules-of-engagement.md
│
├── evidence/
│   ├── finding-01-sql-injection/
│   ├── finding-02-lfi/
│   ├── finding-03-exposed-backup-config/
│   ├── finding-04-command-injection/
│   └── finding-05-file-upload/
│
├── findings/
│   ├── finding-01-sql-injection/
│   ├── finding-02-lfi/
│   ├── finding-03-exposed-backup-config/
│   ├── finding-04-command-injection/
│   └── finding-05-file-upload/
│
├── lab/
│   └── README.md
│
├── poc/
│   ├── sql_injection_poc.py
│   ├── lfi_poc.py
│   ├── exposed_backup_config_poc.py
│   ├── command_injection_poc.py
│   └── file_upload_poc.py
│
├── threat-model/
│   └── threat-model.md
│
└── README.md
```

## 5. Security and Testing Limitations

- All vulnerability testing was conducted against intentionally vulnerable DVWA in an isolated local lab.
- No real student or school data was accessed.
- Findings demonstrate weaknesses in the tested DVWA configuration, not confirmed vulnerabilities in a production school portal.
- Severity ratings are provisional.
- Detection engineering and incident response activities remain separate project phases until their testing and documentation are complete.

## 6. Project Progress

| Phase | Status |
|---|---|
| Task 1 — Lab Setup and Threat Modeling | Completed |
| Task 2 — Vulnerability Assessment | Five findings documented |
| Task 3 — Detection Engineering | Pending |
| Task 4 — Incident Response | Pending |
| Task 5 — Final Documentation and Handover | Pending |

## 7. Author

**Prepared by:** Mubashir Ahmad

**Project:** Secure the School Portal — Detection, Response, and Handover

**Organization:** Ezitech

# Sigma Detection Rules – Testing and Validation Report

**Project:** Secure School Portal SOC
**Author:** Mubashir Ahmad
**Testing Environment:** DVWA, Apache, Elasticsearch 8.18.0 and Sigma CLI
**Log Source:** Apache access logs

## 1. Overview

Three Sigma detection rules were developed and tested against actual Apache access log records generated during the vulnerability assessment PoC activities.

The rules cover:

1. SQL Injection
2. OS Command Injection
3. Suspicious PHP file access in the uploads directory

The rules were converted into Lucene queries and tested against records indexed in Elasticsearch.

## 2. Detection Rules

| Detection Rule | Detection Logic | Severity |
|---|---|---|
| detect_sql_injection.yml | Detects SQL injection patterns in requests to the DVWA SQL injection endpoint | High |
| detect_command_injection.yml | Detects POST requests to the DVWA command injection endpoint | Medium |
| detect_file_upload.yml | Detects GET requests accessing PHP files in the uploads directory | Medium |

## 3. MITRE ATT&CK Mapping

| Attack | MITRE ATT&CK Technique | Technique ID |
|---|---|---|
| SQL Injection | Exploit Public-Facing Application | T1190 |
| Command Injection | Exploit Public-Facing Application | T1190 |
| Command Execution | Unix Shell | T1059.004 |
| PHP Web Shell Activity | Server Software Component: Web Shell | T1505.003 |

These mappings describe the relevant attack behaviours and should not be interpreted as proof that every technique was independently confirmed.

## 4. Testing Methodology

The following process was used:

1. Collected real Apache access log records generated during the PoC activities.
2. Saved the records in three test log files under `sigma/tests/`.
3. Imported five log records into an Elasticsearch test index.
4. Converted all three Sigma rules into Lucene queries.
5. Executed equivalent detection queries against the indexed records.
6. Reviewed matching events and tuned the File Upload rule to reduce false positives.
7. Revalidated all Sigma rules using Sigma CLI.

For accurate wildcard matching, a second Elasticsearch index named `sigma-test-logs-raw` was created with the `message` field mapped as `keyword`. The five original test records were copied into this index.

## 5. Test Results

| Detection | Expected Behaviour | Matching Events | Result |
|---|---|---:|---|
| SQL Injection | Match the SQL injection endpoint and encoded payload | 1 | PASS |
| Command Injection | Match POST requests to the command injection endpoint | 2 | PASS |
| File Upload | Match access to an uploaded PHP file | 1 | PASS |

**Total: 4 matching events across three detection rules after tuning.**

### SQL Injection

The rule matched an Apache GET request containing the encoded payload:

`1%27+OR+%271%27%3D%271`

One matching record was returned by Elasticsearch.

### Command Injection

The rule matched two POST requests to:

`/vulnerabilities/exec/`

Both requests were generated during the Python command injection PoC.

### File Upload

The initial rule matched both the upload POST request and subsequent PHP file access.

During tuning, the rule was changed to alert only on GET requests to PHP files inside:

`/hackable/uploads/`

The final query returned one matching record for:

`soc-upload-check-a25470d9.php`

## 6. False Positive Tuning

The File Upload rule initially detected every POST request to the upload endpoint. This could generate alerts for legitimate file uploads.

To reduce unnecessary alerts, the POST selection was removed.

The final detection condition requires both:

- A GET request to `/hackable/uploads/`
- A PHP file request ending with `.php HTTP/1.1`

This makes the rule more focused on potentially dangerous uploaded PHP file access.

## 7. Sigma Validation

All three rules were checked using Sigma CLI.

Final validation results:

- Rule errors: 0
- Condition errors: 0
- Validation issues: 0

All three rules also converted successfully into Lucene queries.

## 8. Limitations

- Standard Apache access logs do not record HTTP POST request bodies. Therefore, the Command Injection rule detects access to the vulnerable endpoint, not the actual injected command.
- The File Upload rule detects subsequent access to an uploaded PHP file. It does not inspect the uploaded file contents.
- The SQL Injection rule identifies suspicious request patterns but an HTTP 200 response alone does not prove successful exploitation.
- The testing dataset contains five selected PoC log records. It is not a large-scale production detection evaluation.
- The rules are designed and tested for the DVWA lab environment and may require adaptation for a real school portal.

## 9. Conclusion

Three Sigma detection rules were created, validated, converted into Lucene queries and tested against real Apache access log records generated during the vulnerability assessment.

All three rules successfully matched their intended test events. The File Upload rule was also tuned to reduce false positives.

This work demonstrates a basic detection engineering workflow, from vulnerability evidence collection to Sigma rule development, Elasticsearch testing and detection tuning.
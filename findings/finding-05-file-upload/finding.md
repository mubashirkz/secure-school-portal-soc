
# Finding 05: Unrestricted PHP File Upload Leading to Server-Side Code Execution

## 1. Summary

The DVWA File Upload module accepted a PHP file without rejecting its executable file type. The uploaded file was stored in the web-accessible uploads directory and executed when requested through the browser.

This confirms that an uploaded PHP file can execute on the web server.

## 2. Affected Component

- Application: Damn Vulnerable Web Application (DVWA)
- Module: File Upload
- Endpoint: `/vulnerabilities/upload/`
- Uploaded file location: `/hackable/uploads/`
- Security level: Low
- Environment: Local isolated assessment lab

## 3. Steps to Reproduce

1. Log in to DVWA.
2. Set the security level to Low.
3. Open the File Upload module.
4. Upload a harmless `.txt` test file and confirm it is accessible.
5. Upload a harmless PHP file containing a fixed text marker.
6. Request the uploaded PHP file through its public URL.

## 4. Proof of Concept

The harmless PHP test file contained:

```php
<?php echo "PHP_UPLOAD_EXECUTION_CONFIRMED"; ?>
```

The application accepted the file and displayed:

```text
../../hackable/uploads/upload-test.php succesfully uploaded!
```

Requesting the uploaded file returned:

```text
PHP_UPLOAD_EXECUTION_CONFIRMED
```

This confirms server-side PHP execution.

## 5. Security Impact

An attacker who can upload files may be able to place executable scripts on the server and trigger their execution through a web request.

Depending on server permissions and configuration, this could lead to:

- Unauthorized server-side code execution.
- Exposure or modification of application data accessible to the web-server account.
- Further compromise if additional weaknesses are present.

This assessment did not test persistence, privilege escalation, or access to unrelated system files.

## 6. Classification

- CWE: CWE-434 — Unrestricted Upload of File with Dangerous Type.
- OWASP Top 10 (2021): A05:2021 — Security Misconfiguration.
- Provisional Severity: High.

The severity is provisional and should be reviewed against the real application's authentication requirements, upload restrictions, and server configuration.

## 7. Evidence

- `evidence/finding-05-file-upload/Finding-05-PHP-Upload-Execution.PNG`
- `evidence/finding-05-file-upload/poc-execution.txt` (to be added)

## 8. Recommended Remediation

1. Allow only explicitly approved file extensions and content types.
2. Validate file contents rather than trusting the supplied filename or MIME type.
3. Generate server-side filenames instead of retaining user-supplied names.
4. Store uploaded files outside the web root where possible.
5. Disable script execution in upload directories.
6. Apply file-size limits and access controls.
7. Log upload attempts and rejected files for security monitoring.

## 9. Assessment Limitations

Testing was performed against the intentionally vulnerable DVWA application at Low security level in an isolated local lab. The result demonstrates the weakness in this lab configuration; it does not establish that a production school portal has the same vulnerability.

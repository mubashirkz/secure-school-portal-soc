# Finding 03: Exposed Backup Configuration File

## 1. Finding ID
F-03

## 2. Title
Exposed Backup Configuration File Through Public Directory Listing

## 3. Severity
**High (Provisional)**

An unauthenticated visitor can access a publicly exposed backup configuration file containing database connection details and a database password.

## 4. Affected Asset
- Application: Damn Vulnerable Web Application (DVWA)
- Affected directory: `/config/`
- Exposed file: `/config/config.inc.php.bak`
- Environment: Local Docker-based security assessment lab

## 5. Description
The Apache web server allows directory listing for the application's `/config/` directory. An unauthenticated visitor can view the directory contents and identify the backup configuration file `config.inc.php.bak`.

The backup file is also directly accessible without authentication. Its contents disclose database configuration information, including the database server address, database name, database username, and password.

The password is redacted in the assessment evidence.

## 6. Steps to Reproduce
1. Access the DVWA application at `http://127.0.0.1:8080/`.
2. Without logging in, request `http://127.0.0.1:8080/config/`.
3. Observe that Apache displays a directory listing containing `config.inc.php.bak`.
4. Request `http://127.0.0.1:8080/config/config.inc.php.bak`.
5. Observe that the server returns HTTP `200 OK` and discloses the configuration file contents without authentication.

## 7. Evidence

- `config-directory-listing.html` — saved response showing the publicly listed configuration files.
- `backup-config-evidence.txt` — saved backup configuration response with the password redacted.
- `Finding-03-Directory-Listing.PNG` — screenshot of the exposed directory listing.
- `Finding-03-Backup-Config.PNG` — screenshot of the accessible backup configuration file.
- `poc-execution.txt` — successful PoC output confirming unauthenticated access and exposure of configuration fields.
- `poc/exposed_backup_config_poc.py` — Python script used to reproduce the finding safely, without displaying the password.


## 8. Impact
An attacker could obtain internal database connection details and potentially use exposed credentials to attempt unauthorized database access, depending on database network accessibility and the privileges assigned to the account.

The assessment confirmed disclosure of the configuration and password value. It did not test database authentication or demonstrate unauthorized database access.

## 9. Recommendations
- Disable directory listing on the web server.
- Prevent public HTTP access to configuration files and backup files.
- Store configuration files outside the web-accessible document root where practical.
- Remove unnecessary backup files from production environments.
- Restrict database access to trusted application components.
- Rotate credentials if exposed outside an isolated test environment.

## 10. Classification
- CWE-530: Exposure of Backup File to an Unauthorized Control Sphere.
- OWASP Top 10 2021: A05 - Security Misconfiguration.

## 11. Assessment Status
**Confirmed.** Unauthenticated directory listing and direct retrieval of the backup configuration file were reproduced in the local assessment lab.

Severity is provisional and should be reviewed against the actual deployment context.

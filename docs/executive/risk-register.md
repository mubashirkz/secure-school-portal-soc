# Risk Register
## Secure School Portal SOC

**Project:** Secure School Portal SOC  
**Client:** Ezitech / Bright Future School  
**Prepared by:** Mubashir Ahmad  
**Date:** 5 December 2026  
**Status:** Draft – Lab Assessment Findings

## 1. Purpose

This risk register summarises the five security risks identified during testing of the intentionally vulnerable DVWA lab. It records their potential business impact and recommended mitigation strategies.

**Important:** These findings were confirmed in the isolated lab environment. They do not establish that the production Bright Future School portal has these vulnerabilities.

## 2. Risk Register

| ID | Identified Risk | Severity | Potential Business Impact | Recommended Mitigation |
|---|---|---|---|---|
| R-01 | SQL Injection | High | An attacker could access unauthorised student or school records if a similar weakness existed in a production application. | Use parameterised SQL queries, validate input on the server, and apply least-privilege database permissions. |
| R-02 | Local File Inclusion (LFI) | High (Provisional) | An attacker could access files that should not be publicly available, potentially exposing application information. | Use strict file allowlists, avoid user-controlled file paths, and restrict application file permissions. |
| R-03 | Exposed Backup Configuration | High (Provisional) | Publicly accessible configuration backups could reveal database connection details and credentials. | Disable directory listing, block access to configuration and backup files, store sensitive files outside the web root, and rotate exposed credentials where necessary. |
| R-04 | OS Command Injection | High (Provisional) | An attacker could execute unauthorised operating-system commands through a vulnerable application feature. | Avoid shell execution where possible, validate input, use safe APIs, and run application services with limited permissions. |
| R-05 | Unrestricted PHP File Upload | High (Provisional) | An attacker could upload executable files, potentially allowing unauthorised server-side code execution. | Allow only approved file types, validate file contents, store uploads outside the web root, and disable script execution in upload directories. |

## 3. Risk Treatment Priorities

1. **Priority 1 – Prevent injection attacks:** Address SQL injection and command injection through secure coding and input handling.
2. **Priority 2 – Protect sensitive files:** Prevent public access to configuration files, backups, and unintended file paths.
3. **Priority 3 – Secure file uploads:** Validate uploaded files and prevent executable content from running.
4. **Priority 4 – Improve monitoring:** Use application and web server logs with Sigma detection rules to identify suspicious activity.
5. **Priority 5 – Verify remediation:** Retest affected application features after fixes and document the results.

## 4. Monitoring and Review

The SOC should review relevant Apache access logs, application logs, and database logs where available. The existing Sigma rules provide initial detection coverage for selected SQL injection, command injection, and PHP upload access patterns.

Detection rules should be tested and adjusted against the actual application logging format before production use.

## 5. Assessment Limitations

- Testing was conducted in an intentionally vulnerable DVWA environment.
- The assessment did not confirm that the production school portal contains these weaknesses.
- Severity ratings are based on observed lab behaviour and potential impact; provisional ratings require further validation.
- The testing did not include a full production security assessment or verification of remediation.

## 6. Conclusion

The five risks identify security controls that should be prioritised when developing and maintaining the school portal. Secure coding, restricted file access, controlled uploads, least-privilege permissions, and effective monitoring can reduce the likelihood and impact of similar weaknesses.

**Prepared by:** Mubashir Ahmad  
**Project:** Secure School Portal SOC
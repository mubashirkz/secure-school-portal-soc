# Bright Future School – Demonstration Portal

**Project:** Secure School Portal SOC  
**Client:** Ezitech  
**Prepared by:** Mubashir Ahmad  
**Application Type:** Static demonstration website  
**Deployment Target:** Netlify

## 1. Overview

This directory contains a separate, hardened demonstration school portal developed for the Secure School Portal SOC project.

The portal demonstrates a simple school information website with a responsive layout and browser security controls.

It is completely separate from the intentionally vulnerable DVWA testing environment.

## 2. Technologies

- HTML5 – Website structure
- CSS3 – Responsive styling and layout
- Netlify – Planned static website hosting
- Netlify `_headers` – HTTP security header configuration

## 3. Website Features

- School homepage and navigation
- Student services information
- School announcements information section
- About section
- Contact information
- Security awareness notice
- Responsive layout for desktop and mobile devices

## 4. Security Controls

The `_headers` file defines the following security headers:

| Header | Purpose |
|---|---|
| X-Content-Type-Options | Prevents MIME-type sniffing |
| X-Frame-Options | Helps prevent clickjacking |
| Referrer-Policy | Controls referrer information |
| Permissions-Policy | Disables unnecessary browser features |
| Strict-Transport-Security | Requests HTTPS enforcement from supporting browsers |
| Content-Security-Policy | Restricts permitted content sources |

These controls are configured for the current static website. Their actual delivery and behaviour must be verified after deployment.

## 5. Deployment Plan

The website is designed for deployment using Netlify's static hosting service.

Planned deployment process:

1. Push the website files to the GitHub repository.
2. Connect the repository to Netlify.
3. Select `deployment/portal` as the publishing directory.
4. Deploy the static website.
5. Verify the public website and response security headers.
6. Capture deployment evidence for the project handover.

## 6. Security Limitations

- This is a demonstration website, not a production school management system.
- It does not provide real student accounts or authentication.
- It does not store or process student records.
- It does not connect to a database.
- It does not collect personal information.
- The Netlify security headers must be tested against the deployed website.
- The website does not replace a full security assessment of a production school portal.

## 7. Relationship to the Security Lab

The demonstration portal is separate from the DVWA and Elasticsearch environment.

DVWA remains an intentionally vulnerable application used only for authorized security testing inside the local lab.

Elasticsearch also remains local and private. It will not be exposed through the public website.

## 8. Project Status

**Current status:** Local development completed; public deployment pending.

Deployment verification, screenshots, and final handover documentation will be added after hosting is configured.
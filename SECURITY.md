# Security Policy

## Purpose

The Universal Cloud Print System (UCPS) handles user accounts, uploaded documents, print jobs, printer-node communications, and operator actions. Security reports are welcome and help improve the safety and reliability of the project.

This policy applies to the UCPS web portal, PHP API, SQLite data layer, document storage, Python print-node clients, deployment configuration, and related scripts maintained in this repository.

## Supported versions

| Version | Security support |
|---|---|
| Latest code on the default branch | Reports accepted |
| Older commits/releases | Not guaranteed; report if the issue also affects the latest version |

The project does not currently publish a formal versioned security-support lifecycle. Please include the commit hash or release identifier you tested.

## Reporting a vulnerability

**Please do not disclose suspected vulnerabilities through public GitHub Issues, pull requests, discussions, or social media before the maintainer has investigated them.**

Preferred method:

1. Open the repository's **Security** tab.
2. Use **Report a vulnerability** if private vulnerability reporting is enabled.
3. Include the technical details listed below.

Private reporting page: https://github.com/wahidfarhan/UniversalPrinter/security

If private vulnerability reporting is unavailable, send serious or sensitive security reports directly to:

**Security contact:** [Maloy Roy Orko](mailto:Maloyroyorkooo@gmail.com) — Maloyroyorkooo@gmail.com

Please use this address only for responsible security disclosures. Do not send passwords, live credentials, private keys, or real user documents. Do not assume that a public GitHub issue is a confidential channel.

### What to include

A useful report should include:

- A concise title and affected component.
- The affected commit, version, deployment type, and relevant configuration.
- A description of the security impact and realistic attack prerequisites.
- Clear, minimal reproduction steps.
- A non-destructive proof of concept, where possible.
- Relevant request/response excerpts with passwords, tokens, personal data, and document contents removed.
- The attacker's required access level and the victim or system impact.
- Suggested remediation, if known.

Please do not attach real customer documents, live credentials, private keys, database dumps, or other sensitive personal information. Use synthetic test data.

## Scope

The following UCPS components are in scope when maintained in this repository:

- Browser portal and client-side application logic.
- PHP authentication, registration, profile, and account-related endpoints.
- Document upload, storage, preview, retrieval, rename, and deletion.
- Print-job creation, queue acquisition, cancellation, status updates, and cleanup.
- Printer registration, synchronization, and status reporting.
- Operator workflows and payment-status transitions.
- Python GUI and command-line print-node clients.
- SQLite initialization, schema migrations, and database access.
- CORS, web-server rules, deployment scripts, and configuration files.

### Areas of particular interest

Reports may include, but are not limited to:

1. **Authentication and identity**
   - Authentication bypass or account takeover.
   - Password handling or credential exposure.
   - Session/token weaknesses, if applicable.
   - Trusting client-supplied identity or role values.

2. **Authorization and tenant isolation**
   - Access to another user's documents or print jobs.
   - Unauthorized operator actions.
   - Insecure direct object references.
   - Cross-account access through guessed or modified identifiers.

3. **File and document handling**
   - Upload validation bypass.
   - Path traversal or unsafe file path construction.
   - Unauthorized file download or disclosure.
   - Unsafe document processing or preview behavior.
   - Inadequate cleanup or retention of sensitive documents.

4. **Printer-node and queue security**
   - Unauthorized queue acquisition.
   - Printer-node impersonation.
   - Forged job completion or failure callbacks.
   - Unauthorized printer registration or status changes.
   - Unsafe handling or execution of downloaded print files.

5. **Payment and job integrity**
   - Unauthorized payment-status modification.
   - Bypassing required payment approval.
   - Job price, copies, page-count, or status manipulation.
   - Race conditions or duplicate processing that affect job integrity.

6. **Transport, configuration, and deployment**
   - TLS certificate verification failures.
   - Exposed secrets or sensitive configuration.
   - Insecure CORS or web-server configuration.
   - Publicly reachable diagnostic, reset, backup, or deployment utilities.
   - Sensitive errors or logs disclosed to unauthenticated users.

7. **Injection and web vulnerabilities**
   - SQL injection.
   - Cross-site scripting (XSS).
   - Cross-site request forgery (CSRF).
   - Server-side request forgery (SSRF), where an affected feature makes server-side requests.
   - Command injection or unsafe invocation of local print utilities.

## Testing rules and responsible disclosure

Researchers must:

- Test only a local copy, systems they own, or deployments for which they have explicit written authorization.
- Use synthetic accounts, documents, and payment data.
- Avoid viewing, downloading, changing, or deleting another person's real documents or records.
- Avoid printing documents without the owner's permission.
- Avoid destructive actions, denial-of-service testing, resource exhaustion, or tests that disrupt a live print shop.
- Avoid social engineering, phishing, physical attacks, and attacks against third-party services.
- Stop testing if sensitive information belonging to another person is exposed.
- Share only the minimum evidence needed to demonstrate the issue.
- Allow reasonable time for investigation and remediation before public disclosure.

Do not test the public demo or any production instance unless the owner has explicitly authorized the testing.

## Out of scope

Unless a clear security impact is demonstrated, the following are generally not considered valid vulnerability reports:

- Missing security headers without a demonstrated exploit or meaningful impact.
- Scanner output without a reproducible security consequence.
- Purely theoretical issues or best-practice recommendations without an exploitable weakness.
- Denial-of-service, spam, brute-force, or resource-exhaustion testing.
- Social engineering, phishing, and physical security attacks.
- Issues in third-party libraries or services that do not create a vulnerability in UCPS itself.
- Vulnerabilities requiring a compromised device, account, or administrator when that compromise is not part of the reported UCPS weakness.
- Bugs limited to unsupported historical code and not reproducible on the latest supported code.

This out-of-scope list does not prevent maintainers from accepting useful hardening recommendations.

## Response process

After receiving a report, maintainers intend to:

1. Acknowledge receipt when practical.
2. Review the report and request clarification if needed.
3. Reproduce the issue in a controlled environment.
4. Assess severity, affected versions, and potential impact.
5. Develop and test a remediation.
6. Coordinate disclosure with the reporter where appropriate.
7. Publish relevant security information after a fix or mitigation is available.

No fixed response or remediation SLA is currently promised. Response time depends on maintainer availability, report quality, and issue complexity.

## Recognition

The project appreciates good-faith security research and responsible disclosure. Public acknowledgment is subject to maintainer agreement and the reporter's preference. No bounty or monetary reward is currently promised.

---

**Project:** Universal Cloud Print System (UCPS)  
**Repository:** https://github.com/wahidfarhan/UniversalPrinter

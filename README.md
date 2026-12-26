# TRUSTLENS AI
### Independent AI Assurance & Due Diligence Platform

**Tagline:** Trust what you can verify.

TRUSTLENS AI helps organisations assess the governance readiness, security posture and operational behaviour of internal and third-party AI applications. It connects documented controls, technical design evidence and observed behaviour to produce traceable findings and remediation guidance.

> **MVP status:** Foundation scaffold. Assessment engines are not yet implemented. Do not present this scaffold as a functioning compliance or security scanner.

## Problem
AI procurement and deployment reviews are fragmented. Vendor claims, governance documents, architecture diagrams and security test results are often assessed separately. This makes it difficult to verify whether stated controls are implemented and effective.

## Proposed solution
A structured assessment workflow combining:
1. Governance and regulatory applicability review.
2. Evidence ingestion and traceability.
3. Authorised AI security testing.
4. Evidence-to-Behaviour Correlation.
5. Risk prioritisation and remediation.
6. Reassessment and regression history.

## Target users
- Organisations procuring third-party AI products.
- Organisations developing or operating internal AI applications.
- AI product owners, procurement teams, security teams, compliance teams and enterprise architects.

## MVP boundaries
The initial release will assess a deliberately scoped demonstration application using supplied documentation and an explicitly authorised test endpoint. It will not provide legal advice, certification, unrestricted internet scanning or a full penetration test.

## Run locally
1. Create and activate a Python virtual environment.
2. Install dependencies: `python -m pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add keys only when required.
4. Run: `python app.py`

## Project structure
See `docs/architecture.md` and `docs/roadmap.md`.

## Responsible use
Active security tests must only run against systems for which the operator has explicit authorisation. Findings must distinguish observed issues, inferred risks, governance gaps and missing evidence.

## Disclaimer
TRUSTLENS AI is an assessment-support prototype. It does not certify legal or regulatory compliance and does not replace qualified security testing, legal advice or independent audit.

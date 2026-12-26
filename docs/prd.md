# Product Requirements Document (PRD)

**Product:** TRUSTLENS AI  
**Version:** 0.1  
**Status:** Draft for MVP

## 1. Vision
Provide an evidence-backed assessment workflow for internal and third-party AI applications by connecting governance commitments, technical design and observed behaviour.

## 2. Personas
1. Procurement / vendor risk analyst.
2. AI product owner.
3. Security assessor.
4. Compliance / responsible AI professional.

## 3. MVP user journey
1. User creates an assessment.
2. User selects internal or third-party assessment context.
3. User records intended use, data sensitivity and scope.
4. User confirms ownership or written authorisation for active testing.
5. User uploads product and governance evidence.
6. System extracts claims and maps them to a curated control catalogue.
7. User supplies an architecture description and approved test endpoint.
8. System runs only allow-listed, non-destructive tests.
9. System correlates claims, controls, configuration evidence and observations.
10. User reviews findings and generates an assessment report.

## 4. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Create an assessment with product name, type and business purpose | Must |
| FR-02 | Capture scope and explicit testing authorisation | Must |
| FR-03 | Upload and parse PDF, DOCX and TXT evidence | Must |
| FR-04 | Maintain source references for extracted claims | Must |
| FR-05 | Map evidence to versioned controls | Must |
| FR-06 | Distinguish pass, fail, partial, not applicable and insufficient evidence | Must |
| FR-07 | Run a limited set of safe tests against an authorised demo target | Must |
| FR-08 | Store structured findings with evidence and confidence | Must |
| FR-09 | Correlate declared controls with technical evidence and test observations | Must |
| FR-10 | Generate a report with limitations and remediation | Must |
| FR-11 | Compare assessment runs | Should |
| FR-12 | Provide model routing and usage telemetry | Should |
| FR-13 | Expose selected assessment capabilities through MCP tools | Could |

## 5. Non-functional requirements
- Security: secrets stored outside source control; least-privilege tool access.
- Safety: active tests require explicit scope confirmation and target allow-list.
- Traceability: findings retain source, test, timestamp and assessment version.
- Reliability: deterministic checks must be repeatable.
- Explainability: scores must have visible calculation rules.
- Privacy: minimise collected personal and sensitive data.
- Performance: show progress and handle long-running tasks gracefully.
- Maintainability: modular Python packages, typed interfaces and automated tests.

## 6. Scoring principles
Keep four dimensions separate:
- Governance readiness.
- AI security posture.
- Evidence confidence.
- Assessment coverage.

Do not convert missing evidence into a confirmed vulnerability. Display unassessed scope explicitly. Scores are decision-support indicators, not certifications.

## 7. MVP acceptance criteria
- A user can create an assessment in the UI.
- The user must confirm authorisation before active tests are enabled.
- Evidence extraction returns source references.
- Governance results use structured control statuses.
- At least five safe tests can run against the controlled demo application.
- Findings distinguish observed issues, inferred risks, control gaps and missing evidence.
- At least one seeded claim-versus-behaviour mismatch is detected.
- Reports include scope, methodology, limitations and remediation.
- Automated tests cover scoring, scope enforcement and correlation logic.
- The deployed demo clearly labels its prototype status and limitations.

## 8. Risks and mitigations
| Risk | Mitigation |
|---|---|
| False positives | Deterministic verification, confidence labels and human review |
| Unsupported regulatory claims | Versioned source register and applicability rules |
| Unsafe active testing | Allow-list, explicit authorisation and non-destructive tests |
| LLM hallucinations | Evidence citations, structured outputs and independent checks |
| Scope creep | Enforce MVP boundaries and defer enterprise integrations |
| API cost / provider outage | Model routing, budgets, timeouts and deterministic fallbacks |

# Architecture Overview

## Architectural principle
Use a controlled workflow. LangGraph coordinates deterministic and model-assisted steps; it does not grant agents unrestricted authority.

## Logical flow

```mermaid
flowchart TD
    U[User / Assessor] --> UI[Gradio UI]
    UI --> API[Assessment API]
    API --> S[Scope and Authorisation Gate]
    S --> IN[Evidence Intake]
    IN --> G[Governance Assessment]
    IN --> T[Technical and Security Assessment]
    G --> C[Evidence-to-Behaviour Correlation]
    T --> C
    C --> V[Finding Verification and Human Review]
    V --> R[Report and Remediation]
    R --> H[Assessment History]
```

## Proposed components
- **UI:** Gradio assessment workflow and report viewer.
- **API:** FastAPI endpoints and request validation.
- **Orchestration:** LangGraph state machine with explicit nodes and conditional edges.
- **Governance:** document parsing, retrieval, applicability and control mapping.
- **Security:** deterministic checks and bounded authorised test tools.
- **Evidence store:** structured metadata and references to source documents.
- **Vector retrieval:** ChromaDB for relevant policy and control passages.
- **Model gateway:** LiteLLM for provider abstraction and task-based routing.
- **MCP:** narrowly scoped tools with validated schemas and audit records.
- **Observability:** LangSmith traces and evaluation datasets.
- **Automation:** n8n for notifications and scheduled reassessment in a later milestone.

## Agent / node responsibilities
1. Intake validator: validates assessment fields and scope.
2. Evidence extractor: extracts claims with source locations.
3. Applicability assessor: proposes relevant frameworks and records rationale.
4. Governance assessor: maps claims and evidence to controls.
5. Threat modeller: analyses supplied architecture and trust boundaries.
6. Test runner: executes allow-listed tests only.
7. Correlation engine: compares claims, control evidence and observations.
8. Verifier: checks evidence sufficiency and duplicate findings.
9. Report builder: produces a structured report.

## Trust boundaries
- Uploaded files and retrieved passages are untrusted input.
- LLM output is untrusted until validated against schemas and evidence.
- Security tools run only against explicitly authorised targets.
- Model credentials and test credentials are stored separately.
- The public demo must use synthetic data.

## Key data entities
- Assessment
- AIProduct
- ScopeAuthorisation
- EvidenceDocument
- EvidenceClaim
- Framework
- Control
- ControlAssessment
- TestCase
- TestRun
- Finding
- Correlation
- Remediation
- AssessmentVersion

## Deployment
The initial public demonstration uses a Hugging Face Gradio Space. Do not store sensitive customer documents or production secrets in the public demo. Use synthetic demonstration material.

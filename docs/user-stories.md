# User Stories and Acceptance Criteria

## US-01: Create an assessment
As an assessor, I want to register an AI product and its intended business use so that the assessment has a defined context.

**Acceptance criteria**
- Product name, assessment type and business purpose are required.
- An assessment ID is generated.
- Missing required fields produce actionable validation messages.

## US-02: Confirm assessment scope
As an assessor, I want to record ownership or written authorisation so that active testing cannot run against an unapproved target.

**Acceptance criteria**
- Scope and authorisation are explicit.
- Active tests remain disabled until authorisation is confirmed.
- Target endpoints must match an allow-list.

## US-03: Upload evidence
As a compliance analyst, I want to upload governance and product documents so that the platform can extract relevant claims.

**Acceptance criteria**
- Supported file types and size limits are shown.
- Extraction retains file name and page/section reference where available.
- Unsupported or unreadable files are reported.

## US-04: Assess governance controls
As a risk analyst, I want evidence mapped to relevant controls so that I can identify gaps.

**Acceptance criteria**
- Each control has an applicability status and assessment status.
- Each non-trivial conclusion links to evidence or is marked as an inference.
- Missing evidence is not automatically treated as a confirmed failure.

## US-05: Run authorised security tests
As a security assessor, I want to execute bounded tests against an authorised demo target so that I can identify AI-specific weaknesses.

**Acceptance criteria**
- Tests are restricted to approved targets.
- Tests are non-destructive and logged.
- Results include test ID, timestamp, input category and observed outcome.

## US-06: Correlate evidence
As an AI product owner, I want documented controls compared with technical evidence and observed behaviour so that contradictions are visible.

**Acceptance criteria**
- Correlations identify the claim, control and observation.
- The system explains why they conflict.
- Severity and confidence are separate fields.
- A reviewer can mark a finding confirmed, rejected or needs review.

## US-07: Generate an assurance report
As a decision-maker, I want an executive and technical report so that I can make an informed decision.

**Acceptance criteria**
- Report includes scope, method, limitations and assessment date.
- Findings link to evidence.
- Governance, security, confidence and coverage remain separate.

## US-08: Reassess after remediation
As an engineering lead, I want to rerun relevant tests after a fix so that I can verify the change.

**Acceptance criteria**
- Previous assessment is retained.
- New results are compared with previous results.
- A finding is not marked resolved without supporting verification.

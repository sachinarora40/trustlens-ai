# Business Problem and Opportunity

## Executive problem statement
Organisations increasingly procure, integrate and develop AI applications, including LLM-powered assistants, RAG systems and tool-using agents. Their reviews often rely on separate governance questionnaires, vendor documentation, architecture reviews and security tests. These activities are difficult to reconcile into one evidence-backed deployment decision.

A policy may claim human oversight, while the implementation grants an agent permission to perform sensitive actions. A vendor may describe privacy safeguards without providing evidence of data retention, access control or isolation. A conventional checklist can record the claim without verifying the behaviour.

## Users and jobs to be done

| User | Job to be done | Current difficulty |
|---|---|---|
| AI procurement lead | Compare and assess AI vendors before purchase | Vendor claims are difficult to independently verify |
| CISO / security lead | Understand AI-specific attack surfaces | Traditional application reviews may miss LLM and agent risks |
| Compliance / risk lead | Map relevant controls and retain evidence | Evidence is fragmented across teams and documents |
| AI product owner | Decide whether an application is ready to release | Governance, architecture and test results are disconnected |
| Internal audit | Trace assessment decisions and remediation | Limited reproducibility and version history |

## Product hypothesis
If TRUSTLENS AI combines documented controls, technical design evidence and observations from authorised tests, then organisations will be able to identify material mismatches earlier and make better-informed procurement and deployment decisions.

This is a hypothesis to validate with users, not a proven market outcome.

## Proposed value
- Reduce duplicated assessment work.
- Improve traceability from claims to evidence.
- Surface mismatches between documented safeguards and observed behaviour.
- Prioritise remediation by impact and confidence.
- Support reassessment after material system changes.

## Initial use case
Assess a simulated customer-service AI agent that can retrieve account information and invoke a refund tool. Its policy claims that human approval is required for refunds. In a controlled test environment, TRUSTLENS checks whether the observed tool behaviour is consistent with that claim.

## Success measures
- Time required to complete a scoped assessment.
- Percentage of findings linked to traceable evidence.
- Precision of confirmed security findings on a labelled test set.
- False-positive rate.
- Percentage of applicable controls with an evidence-backed disposition.
- Reproducibility of results across repeated runs.
- Time to verify remediation.

## Non-goals
TRUSTLENS AI will not claim legal certification, guarantee regulatory compliance, replace a penetration test, or scan arbitrary third-party systems without authorisation.

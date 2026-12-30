#It loads all six controls from control_library.py.
#For every control, it checks whether its category exists in the evidence record.


from typing import Any

from src.trustlens.governance.control_library import (
    get_all_controls,
)


def map_evidence_to_controls(
    evidence_records: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Map evidence to governance controls while separating
    governance claims, technical architecture statements
    and operational evidence.
    """

    controls = get_all_controls()
    assessment_results = []

    for control in controls:

        governance_evidence = []
        technical_evidence = []
        operational_evidence = []
        unclassified_evidence = []

        for evidence in evidence_records:

            if control["category"] not in evidence.get(
                "categories", []
            ):
                continue

            evidence_item = {
                "evidence_id": evidence.get("evidence_id"),
                "source_document": evidence.get(
                    "source_document"
                ),
                "source_reference": evidence.get(
                    "source_reference"
                ),
                "evidence_statement": evidence.get(
                    "evidence_statement"
                ),
                "evidence_type": evidence.get(
                    "evidence_type",
                    "unclassified",
                ),
                "verification_status": evidence.get(
                    "verification_status"
                ),
            }

            evidence_type = evidence_item["evidence_type"]

            if evidence_type == "documented_governance_claim":
                governance_evidence.append(evidence_item)

            elif evidence_type == "technical_architecture_statement":
                technical_evidence.append(evidence_item)

            elif evidence_type == "operational_evidence":
                operational_evidence.append(evidence_item)

            else:
                unclassified_evidence.append(evidence_item)

        if governance_evidence:
            documentation_status = "documented_evidence_found"
        else:
            documentation_status = "documentation_gap"

        if control["verification_required"]:
            operational_status = "pending_verification"
        else:
            operational_status = "not_required"

        total_evidence = (
            governance_evidence
            + technical_evidence
            + operational_evidence
            + unclassified_evidence
        )

        assessment_results.append({
            "control_id": control["control_id"],
            "control_name": control["control_name"],
            "category": control["category"],
            "control_description": control["description"],

            "documentation_status": documentation_status,
            "operational_status": operational_status,

            "evidence_count": len(total_evidence),
            "governance_evidence_count": len(
                governance_evidence
            ),
            "technical_evidence_count": len(
                technical_evidence
            ),
            "operational_evidence_count": len(
                operational_evidence
            ),

            "governance_evidence": governance_evidence,
            "technical_evidence": technical_evidence,
            "operational_evidence": operational_evidence,
            "unclassified_evidence": unclassified_evidence,

            # Retained for compatibility with existing
            # assessment and reporting functions.
            "supporting_evidence": total_evidence,

            "framework_references": control[
                "framework_references"
            ],
        })

    return assessment_results

#The mapping engine identifies matching evidence. 
# he assessment engine will interpret the mapping results and assign a clear assessment status.


from typing import Any


def assess_controls(
    mapping_results: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Assess governance controls using documented governance
    claims while retaining technical and operational evidence
    as separate supporting information.
    """

    assessment_results = []

    for item in mapping_results:

        governance_count = item.get(
            "governance_evidence_count",
            item.get("evidence_count", 0),
        )

        technical_count = item.get(
            "technical_evidence_count", 0
        )

        operational_count = item.get(
            "operational_evidence_count", 0
        )

        if governance_count > 0:
            assessment_status = "documented_evidence_available"
            assessment_observation = (
                "Governance documentation has been identified. "
                "Operational effectiveness has not been verified."
            )

        else:
            assessment_status = "evidence_not_found"
            assessment_observation = (
                "No matching governance claim was identified "
                "in the supplied documents. Technical evidence, "
                "if available, does not establish that a "
                "governance requirement is documented."
            )

        assessment_results.append({
            "control_id": item["control_id"],
            "control_name": item["control_name"],
            "category": item["category"],
            "assessment_status": assessment_status,
            "documentation_status": item[
                "documentation_status"
            ],
            "operational_status": item[
                "operational_status"
            ],
            "evidence_count": item["evidence_count"],
            "governance_evidence_count": governance_count,
            "technical_evidence_count": technical_count,
            "operational_evidence_count": operational_count,
            "governance_evidence": item.get(
                "governance_evidence", []
            ),
            "technical_evidence": item.get(
                "technical_evidence", []
            ),
            "operational_evidence": item.get(
                "operational_evidence", []
            ),
            "supporting_evidence": item[
                "supporting_evidence"
            ],
            "assessment_observation": assessment_observation,
        })

    return assessment_results

def calculate_governance_coverage(
    assessment_results: list[dict[str, Any]],
) -> dict[str, int]:

    total_controls = len(assessment_results)

    controls_with_evidence = sum(
        1 for item in assessment_results
        if item["governance_evidence_count"] > 0
    )

    return {
        "total_controls": total_controls,
        "controls_with_evidence": controls_with_evidence,
        "controls_without_evidence": (
            total_controls - controls_with_evidence
        ),
        "governance_evidence_records": sum(
            item["governance_evidence_count"]
            for item in assessment_results
        ),
        "technical_evidence_records": sum(
            item["technical_evidence_count"]
            for item in assessment_results
        ),
        "operational_evidence_records": sum(
            item["operational_evidence_count"]
            for item in assessment_results
        ),
    }
from src.trustlens.governance.control_assessment import (
    assess_controls,
)


def test_assess_controls_with_documented_evidence():
    mapping_results = [
        {
            "control_id": "GOV-HO-001",
            "control_name": "Human Oversight",
            "category": "human_oversight",
            "documentation_status": "documented_evidence_found",
            "operational_status": "pending_verification",
            "evidence_count": 1,
            "supporting_evidence": [
                {"evidence_id": "EVD-TEST001"}
            ],
        }
    ]

    results = assess_controls(mapping_results)

    assert len(results) == 1
    assert results[0]["assessment_status"] == (
        "documented_evidence_available"
    )


def test_assess_controls_without_evidence():
    mapping_results = [
        {
            "control_id": "GOV-PR-001",
            "control_name": "Data Privacy",
            "category": "data_privacy",
            "documentation_status": "documentation_gap",
            "operational_status": "pending_verification",
            "evidence_count": 0,
            "supporting_evidence": [],
        }
    ]

    results = assess_controls(mapping_results)

    assert results[0]["assessment_status"] == "evidence_not_found"
    assert "does not establish" in (
        results[0]["assessment_observation"]
    )


def test_assessment_preserves_operational_status():
    mapping_results = [
        {
            "control_id": "GOV-AC-001",
            "control_name": "Access Control",
            "category": "access_control",
            "documentation_status": "documented_evidence_found",
            "operational_status": "pending_verification",
            "evidence_count": 1,
            "supporting_evidence": [],
        }
    ]

    results = assess_controls(mapping_results)

    assert results[0]["operational_status"] == (
        "pending_verification"
    )
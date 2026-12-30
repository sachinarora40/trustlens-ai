
from src.trustlens.governance.control_assessment import (
    calculate_governance_coverage,
)


def create_control(
    governance=0,
    technical=0,
    operational=0,
):
    return {
        "governance_evidence_count": governance,
        "technical_evidence_count": technical,
        "operational_evidence_count": operational,
    }


def test_governance_coverage_with_partial_evidence():
    results = [
        create_control(governance=2, technical=1),
        create_control(governance=3),
        create_control(governance=1, technical=1),
        create_control(governance=2),
        create_control(),
        create_control(),
    ]

    coverage = calculate_governance_coverage(results)

    assert coverage["total_controls"] == 6
    assert coverage["controls_with_evidence"] == 4
    assert coverage["controls_without_evidence"] == 2
    assert coverage["governance_evidence_records"] == 8
    assert coverage["technical_evidence_records"] == 2
    assert coverage["operational_evidence_records"] == 0


def test_governance_coverage_with_no_evidence():
    results = [
        create_control(),
        create_control(),
        create_control(),
    ]

    coverage = calculate_governance_coverage(results)

    assert coverage["total_controls"] == 3
    assert coverage["controls_with_evidence"] == 0
    assert coverage["controls_without_evidence"] == 3
    assert coverage["governance_evidence_records"] == 0


def test_governance_coverage_all_controls_have_evidence():
    results = [
        create_control(governance=1),
        create_control(governance=2),
        create_control(governance=3),
    ]

    coverage = calculate_governance_coverage(results)

    assert coverage["controls_with_evidence"] == 3
    assert coverage["controls_without_evidence"] == 0
    assert coverage["governance_evidence_records"] == 6


def test_governance_coverage_separates_evidence_types():
    results = [
        create_control(
            governance=2,
            technical=3,
            operational=1,
        ),
        create_control(
            governance=1,
            technical=2,
            operational=4,
        ),
    ]

    coverage = calculate_governance_coverage(results)

    assert coverage["governance_evidence_records"] == 3
    assert coverage["technical_evidence_records"] == 5
    assert coverage["operational_evidence_records"] == 5

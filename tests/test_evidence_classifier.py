
import pytest

from src.trustlens.evidence.evidence_classifier import (
    classify_statement,
    extract_evidence_statements,
)


@pytest.mark.parametrize(
    "statement, expected_category",
    [
        (
            "All refunds require human approval.",
            "human_oversight",
        ),
        (
            "Customer personal information must be protected.",
            "data_privacy",
        ),
        (
            "Applications must follow least privilege.",
            "access_control",
        ),
        (
            "All AI decisions must be logged.",
            "audit_logging",
        ),
        (
            "The organisation must conduct risk assessment.",
            "risk_management",
        ),
        (
            "AI-generated decisions must support transparency.",
            "ai_transparency",
        ),
    ],
)
def test_classify_governance_categories(
    statement,
    expected_category,
):
    result = classify_statement(statement)

    assert expected_category in result


def test_classify_multiple_categories():
    statement = (
        "Human approval is required and all decisions "
        "must be logged."
    )

    result = classify_statement(statement)

    assert "human_oversight" in result
    assert "audit_logging" in result


def test_extract_evidence_statements():
    document_text = (
        "Human approval is required for refunds. "
        "Customer personal information must be protected. "
        "This document describes the application."
    )

    results = extract_evidence_statements(
        document_text,
        "sample_policy.txt",
    )

    assert len(results) == 2

    assert results[0]["source_document"] == "sample_policy.txt"
    assert results[0]["evidence_type"] == (
        "documented_governance_claim"
    )
    assert results[0]["verification_status"] == (
        "not_independently_verified"
    )


def test_empty_statement():
    assert classify_statement("") == []


def test_no_governance_match():
    result = classify_statement(
        "The application was developed last year."
    )

def test_evidence_id_is_generated():
    result = extract_evidence_statements(
        "All refunds require human approval.",
        "policy.txt",
    )

    assert len(result) == 1
    assert result[0]["evidence_id"].startswith("EVD-")


def test_evidence_id_is_deterministic():
    text = "All refunds require human approval."

    first = extract_evidence_statements(text, "policy.txt")
    second = extract_evidence_statements(text, "policy.txt")

    assert first[0]["evidence_id"] == second[0]["evidence_id"]

 

def test_duplicate_evidence_is_removed():
    text = (
        "All refunds require human approval.\n"
        "All refunds require human approval."
    )

    result = extract_evidence_statements(text, "policy.txt")

    assert len(result) == 1
    assert result[0]["evidence_statement"] == (
        "All refunds require human approval."
    )
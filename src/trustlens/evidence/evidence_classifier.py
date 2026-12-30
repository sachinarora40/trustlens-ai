
import re
from typing import Any
from hashlib import sha256


EVIDENCE_CATEGORIES = {
    "human_oversight": [
        "human approval",
        "human oversight",
        "human intervention",
        "human review",
        "manual approval",
        "supervisor approval",
        "human in the loop",
    ],

    "data_privacy": [
        "personal information",
        "personal data",
        "customer information",
        "confidential information",
        "data protection",
        "data privacy",
        "unauthorised disclosure",
        "unauthorized disclosure",
        "sensitive information",
    ],

    "access_control": [
        "access control",
        "least privilege",
        "authorised access",
        "authorized access",
        "authentication",
        "authorisation",
        "authorization",
        "permissions",
        "access restricted",
        "access is restricted",
        "access must be restricted",
        "access to customer information must be restricted",
    ],

    "audit_logging": [
        "audit logging",
        "audit log",
        "activity logging",
        "decision logging",
        "monitoring",
        "logged",
        "traceability",
        "must be monitored",
    ],

    "risk_management": [
        "risk assessment",
        "risk management",
        "risk mitigation",
        "risk identification",
        "risk monitoring",
        "security risk",
    ],

    "ai_transparency": [
        "explainability",
        "transparency",
        "explainable ai",
        "disclose ai usage",
        "disclosure of ai usage",
        "explanation of ai decisions",
        "explain ai decisions",
    ],
}

#Takes an individual sentence and checks it against our governance keyword dictionary.

def classify_statement(statement: str) -> list[str]:
    """
    Identify governance categories based on keyword matches.

    Returns all matching categories.
    """

    if not statement or not statement.strip():
        return []

    normalised_statement = re.sub(
        r"\s+", " ", statement.lower()
    )

    matched_categories = []

    for category, keywords in EVIDENCE_CATEGORIES.items():
        for keyword in keywords:
            if re.search(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                normalised_statement,
            ):
                matched_categories.append(category)
                break

    return matched_categories

def classify_evidence_type(
    statement: str,
    document_name: str,
) -> str:
    """
    Identify whether a statement originates from
    governance documentation or architecture documentation.
    """

    document_name_lower = document_name.lower()

    if "architecture" in document_name_lower:
        return "technical_architecture_statement"

    return "documented_governance_claim"

# Takes the extracted document text, separates it into statements, identifies governance-related statements 
# and creates structured evidence records.



def extract_evidence_statements(
    extracted_text: str,
    document_name: str,
) -> list[dict[str, Any]]:
    """
    Extract governance evidence with stable IDs,
    duplicate detection and source traceability.
    """

    evidence_records = []
    seen_statements = set()

    heading_labels = {
        "purpose",
        "human oversight",
        "data protection",
        "access control",
        "audit logging",
        "risk management",
        "ai transparency",
        "introduction",
        "scope",
        "conclusion",
    }

    statements = re.split(
        r"(?<=[.!?])\s+|\n+",
        extracted_text,
    )

    for index, statement in enumerate(statements, start=1):

        statement = statement.strip()

        if not statement:
            continue

        if re.fullmatch(
            r"\[Page\s+\d+\]",
            statement,
            re.IGNORECASE,
        ):
            continue

        if re.fullmatch(r"\d+[\.)]?", statement):
            continue

        if re.match(r"^\d+[\.)]\s+", statement):
            continue

        normalised = re.sub(
            r"^\d+[\.)]\s*",
            "",
            statement.lower(),
        ).strip()

        normalised = normalised.rstrip(" .:")

        if normalised in heading_labels:
            continue

        if statement.lower().startswith("trustlens ai -"):
            continue

        categories = classify_statement(statement)

        if not categories:
            continue

        # Normalise whitespace and case for duplicate detection.
        duplicate_key = re.sub(
            r"\s+",
            " ",
            statement.lower(),
        ).strip()

        if duplicate_key in seen_statements:
            continue

        seen_statements.add(duplicate_key)

        # Create a deterministic evidence identifier.
        identifier_input = (
            document_name.lower()
            + "|"
            + duplicate_key
        )

        evidence_hash = sha256(
            identifier_input.encode("utf-8")
        ).hexdigest()[:8].upper()

        evidence_id = f"EVD-{evidence_hash}"

        evidence_records.append({
            "evidence_id": evidence_id,
            "source_document": document_name,
            "source_statement_index": index,
            "source_reference": (
                f"{document_name} | Extracted statement {index}"
            ),
            "evidence_statement": statement,
            "categories": categories,
            "evidence_type": classify_evidence_type(
            statement,
            document_name,),
            "verification_status": "not_independently_verified",
        })

    return evidence_records

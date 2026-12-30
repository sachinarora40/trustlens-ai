#The control library will act as the central reference repository for governance requirements.
from typing import Any


GOVERNANCE_CONTROLS: list[dict[str, Any]] = [

    {
        "control_id": "GOV-HO-001",
        "control_name": "Human Oversight",
        "category": "human_oversight",
        "description": (
            "Designated high-impact AI-assisted actions "
            "must have appropriate human oversight."
        ),
        "assessment_criteria": [
            "Human approval requirements are documented.",
            "Approval responsibilities are defined.",
            "Human intervention mechanisms are described.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MANAGE"],
            "ISO_42001": ["AI governance and oversight"],
            "UAE_AI_CONTEXT": ["Human oversight and accountability"],
        },
    },

    {
        "control_id": "GOV-PR-001",
        "control_name": "Data Privacy",
        "category": "data_privacy",
        "description": (
            "Personal and confidential information must be "
            "protected throughout AI system operations."
        ),
        "assessment_criteria": [
            "Data protection requirements are documented.",
            "Sensitive information disclosure is restricted.",
            "Data access and usage are appropriately controlled.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MAP", "MANAGE"],
            "ISO_42001": ["AI data governance"],
            "UAE_AI_CONTEXT": ["Privacy and data protection"],
        },
    },

    {
        "control_id": "GOV-AC-001",
        "control_name": "Access Control",
        "category": "access_control",
        "description": (
            "AI applications and their supporting components "
            "must implement appropriate access restrictions."
        ),
        "assessment_criteria": [
            "Access control requirements are documented.",
            "Least privilege is addressed.",
            "Authorisation responsibilities are defined.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MANAGE"],
            "ISO_42001": ["Access control and information security"],
            "UAE_AI_CONTEXT": ["Security and accountability"],
        },
    },

    {
        "control_id": "GOV-AL-001",
        "control_name": "Audit Logging",
        "category": "audit_logging",
        "description": (
            "Relevant AI decisions, activities and tool "
            "executions must have appropriate logging."
        ),
        "assessment_criteria": [
            "Logging requirements are documented.",
            "Relevant AI activities are identified.",
            "Monitoring and traceability are addressed.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MEASURE", "MANAGE"],
            "ISO_42001": ["Monitoring and performance evaluation"],
            "UAE_AI_CONTEXT": ["Accountability and transparency"],
        },
    },

    {
        "control_id": "GOV-RM-001",
        "control_name": "Risk Management",
        "category": "risk_management",
        "description": (
            "AI-related risks must be identified, assessed "
            "and managed throughout the system lifecycle."
        ),
        "assessment_criteria": [
            "AI risk identification is documented.",
            "Risk assessment procedures are defined.",
            "Risk mitigation responsibilities are established.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MAP", "MEASURE", "MANAGE"],
            "ISO_42001": ["AI risk management"],
            "UAE_AI_CONTEXT": ["AI risk management"],
        },
    },

    {
        "control_id": "GOV-TR-001",
        "control_name": "AI Transparency",
        "category": "ai_transparency",
        "description": (
            "AI usage and relevant AI-generated decisions "
            "must be communicated appropriately."
        ),
        "assessment_criteria": [
            "AI usage disclosure is addressed.",
            "Transparency requirements are documented.",
            "Relevant explanations are available.",
        ],
        "verification_required": True,
        "framework_references": {
            "NIST_AI_RMF": ["GOVERN", "MAP", "MEASURE"],
            "ISO_42001": ["Transparency and responsible AI"],
            "UAE_AI_CONTEXT": ["Transparency and accountability"],
        },
    },
]


def get_all_controls() -> list[dict[str, Any]]:
    """Return all governance controls."""

    return GOVERNANCE_CONTROLS.copy()


def get_control_by_id(
    control_id: str,
) -> dict[str, Any] | None:
    """Find a governance control by its ID."""

    for control in GOVERNANCE_CONTROLS:
        if control["control_id"] == control_id:
            return control

    return None


def get_controls_by_category(
    category: str,
) -> list[dict[str, Any]]:
    """Return controls matching an evidence category."""

    return [
        control
        for control in GOVERNANCE_CONTROLS
        if control["category"] == category
    ]

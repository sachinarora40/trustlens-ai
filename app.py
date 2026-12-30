
import gradio as gr

from src.trustlens.evidence.evidence_classifier import (
    extract_evidence_statements,
)
from src.trustlens.ingestion.document_parser import parse_document

from src.trustlens.governance.mapping_engine import (
    map_evidence_to_controls,
)
from src.trustlens.governance.control_assessment import (
    assess_controls,
    calculate_governance_coverage,
)


APP_TITLE = "TRUSTLENS AI"
APP_DESCRIPTION = (
    "Independent AI Assurance & Due Diligence Platform"
)

def create_assessment(
    product_name,
    product_type,
    business_owner,
    authorised
):
    """Validate and create an AI assessment workspace."""

    if not product_name or not product_name.strip():
        return "Please provide the product name."

    if not authorised:
        return (
            "Authorisation is required before creating "
            "an assessment workspace."
        )

    return (
        f"Assessment workspace created for {product_name.strip()}."
    )


def process_documents(files):
    if not files:
        return "Please upload at least one document.", ""

    results = []
    previews = []

    for file_path in files:
        try:
            document = parse_document(file_path)

            results.append(
                f"SUCCESS: {document['file_name']}\n"
                f"Type: {document['file_type']}\n"
                f"Size: {document['file_size_bytes']} bytes\n"
                f"Pages: {document['page_count'] or 'N/A'}\n"
                f"Characters: {document['character_count']}\n"
                f"SHA-256: {document['file_hash']}\n"
                f"Status: {document['status']}"
            )

            previews.append(
                f"===== {document['file_name']} =====\n\n"
                f"{document['extracted_text'][:10000]}"
            )

        except Exception as error:
            results.append(
                f"ERROR: {file_path}\nReason: {error}"
            )

    return "\n\n".join(results), "\n\n".join(previews)

def analyse_evidence(files):
    if not files:
        return "Please upload documents first."

    all_evidence = []

    for file_path in files:
        try:
            document = parse_document(file_path)

            evidence = extract_evidence_statements(
                document["extracted_text"],
                document["file_name"],
            )

            all_evidence.extend(evidence)

        except Exception as error:
            all_evidence.append({
                "source_document": str(file_path),
                "evidence_statement": f"Processing error: {error}",
                "categories": ["processing_error"],
                "evidence_type": "error",
                "verification_status": "not_assessed",
            })

    if not all_evidence:
        return "No governance-related evidence statements identified."

    output = []

    for index, item in enumerate(all_evidence, start=1):
        output.append(
        f"EVIDENCE {index}\n"
        f"Evidence ID: {item['evidence_id']}\n"
        f"Source: {item['source_document']}\n"
        f"Source Reference: {item['source_reference']}\n"
        f"Statement: {item['evidence_statement']}\n"
        f"Categories: {', '.join(item['categories'])}\n"
        f"Evidence Type: {item['evidence_type']}\n"
        f"Verification: {item['verification_status']}\n"
        f"{'-' * 60}"
    )


    return "\n\n".join(output)



def build_governance_dashboard(assessment_results):
    coverage = calculate_governance_coverage(
        assessment_results
    )

    total_controls = coverage["total_controls"]
    controls_with_evidence = coverage["controls_with_evidence"]
    controls_without_evidence = coverage["controls_without_evidence"]

    coverage_percentage = (
        round(
            (controls_with_evidence / total_controls) * 100,
            1,
        )
        if total_controls > 0
        else 0
    )

    dashboard_data = []

    for item in assessment_results:
        dashboard_data.append([
            item["control_id"],
            item["control_name"],
            (
            "Evidence Available"
            if item["assessment_status"] == "documented_evidence_available"
            else "Evidence Not Found"
            ),
            item["governance_evidence_count"],
            item["technical_evidence_count"],
            item["operational_evidence_count"],
        ])

    return (
        f"Governance Controls: {total_controls}",
        f"Evidence Available: {controls_with_evidence}",
        f"Documentation Gaps: {controls_without_evidence}",
        f"Documentation Coverage: {coverage_percentage}%",
        dashboard_data,
    )



def analyse_governance(files):
    if not files:
        return "Please upload documents first."

    all_evidence = []

    for file_path in files:
        try:
            document = parse_document(file_path)

            evidence = extract_evidence_statements(
                document["extracted_text"],
                document["file_name"],
            )

            all_evidence.extend(evidence)

        except Exception as error:
            return (
                f"Document processing failed: "
                f"{file_path}\nReason: {error}"
            )

    mapping_results = map_evidence_to_controls(all_evidence)
    assessment_results = assess_controls(mapping_results)

    dashboard_results = build_governance_dashboard(
    assessment_results
)

    # Calculate governance coverage metrics
    coverage = calculate_governance_coverage(
    assessment_results
    )

    total_controls = coverage["total_controls"]
    controls_with_evidence = coverage["controls_with_evidence"]
    controls_without_evidence = coverage["controls_without_evidence"]

    total_governance_evidence = coverage[
    "governance_evidence_records"
    ]

    total_technical_evidence = coverage[
    "technical_evidence_records"
    ]

    total_operational_evidence = coverage[
    "operational_evidence_records"
    ]

    # Build assessment report
    output = [
        "TRUSTLENS AI - GOVERNANCE ASSESSMENT",
        "=" * 70,

        "GOVERNANCE COVERAGE SUMMARY",
        "-" * 70,
        f"Total Governance Controls: {total_controls}",
        f"Controls with Documented Evidence: "
        f"{controls_with_evidence}",
        f"Controls with No Matching Evidence: "
        f"{controls_without_evidence}",
        f"Documented Governance Evidence Records: "
        f"{total_governance_evidence}",
        f"Technical Architecture Evidence Records: "
        f"{total_technical_evidence}",
        f"Operational Evidence Records: "
        f"{total_operational_evidence}",
        "=" * 70,

        f"Total Extracted Evidence Records: "
        f"{len(all_evidence)}",
        f"Governance Controls Assessed: {total_controls}",
        "=" * 70,
    ]

    for item in assessment_results:

        output.append(
            f"\nCONTROL: {item['control_name']}\n"
            f"Control ID: {item['control_id']}\n"
            f"Assessment Status: {item['assessment_status']}\n"
            f"Documentation Status: "
            f"{item['documentation_status']}\n"
            f"Operational Status: "
            f"{item['operational_status']}\n\n"
            f"EVIDENCE SUMMARY\n"
            f"Governance Evidence: "
            f"{item['governance_evidence_count']}\n"
            f"Technical Evidence: "
            f"{item['technical_evidence_count']}\n"
            f"Operational Evidence: "
            f"{item['operational_evidence_count']}\n"
            f"Total Evidence: {item['evidence_count']}\n"
            f"\nObservation: "
            f"{item['assessment_observation']}\n"
        )

        evidence_groups = [
            ("Governance Evidence", item["governance_evidence"]),
            (
                "Technical Architecture Evidence",
                item["technical_evidence"],
            ),
            ("Operational Evidence", item["operational_evidence"]),
        ]

        for group_name, evidence_list in evidence_groups:

            if evidence_list:
                output.append(f"\n{group_name}:")

                for evidence in evidence_list:
                    output.append(
                        f"\n- Evidence ID: {evidence['evidence_id']}"
                        f"\n  Source: {evidence['source_document']}"
                        f"\n  Statement: {evidence['evidence_statement']}"
                        f"\n  Verification: "
                        f"{evidence['verification_status']}"
                    )

        output.append("\n" + "-" * 70)

    output.append(
        "\nASSESSMENT LIMITATION:\n"
        "This summary measures documented evidence coverage only. "
        "It is not a compliance score or confirmation of control "
        "effectiveness. Independent verification is required."
    )

    return (
    *dashboard_results,
    "\n".join(output),
)



with gr.Blocks(title=APP_TITLE) as demo:

    gr.Markdown(f"# {APP_TITLE}")
    gr.Markdown(APP_DESCRIPTION)

    gr.Markdown("## Document Intelligence")

    gr.Markdown(
        "Upload AI governance policies, privacy policies "
        "or technical architecture documents."
    )

    uploaded_files = gr.File(
        label="Upload documents",
        file_count="multiple",
        file_types=[".pdf", ".docx", ".txt"],
        type="filepath"
    )

    process_button = gr.Button("Process Documents")

    metadata_output = gr.Textbox(
        label="Processing Results",
        lines=12
    )

    extracted_output = gr.Textbox(
        label="Extracted Document Content",
        lines=20
    )

    process_button.click(
        fn=process_documents,
        inputs=uploaded_files,
        outputs=[metadata_output, extracted_output]
    )

    gr.Markdown("## Governance Evidence Classification")

    analyse_button = gr.Button(
        "Analyse Governance Evidence"
    )

    evidence_output = gr.Textbox(
        label="Classified Governance Evidence",
        lines=25
    )

    analyse_button.click(
        fn=analyse_evidence,
        inputs=uploaded_files,
        outputs=evidence_output
    )

    gr.Markdown("## Governance Control Assessment")

    gr.Markdown("### Governance Overview")

    with gr.Row():
        total_controls_output = gr.Textbox(
            label="Total Controls",
            interactive=False,
        )

        evidence_available_output = gr.Textbox(
            label="Evidence Available",
            interactive=False,
        )

        documentation_gaps_output = gr.Textbox(
            label="Documentation Gaps",
            interactive=False,
        )

        coverage_percentage_output = gr.Textbox(
            label="Documentation Coverage",
            interactive=False,
        )

    governance_table = gr.Dataframe(
        headers=[
            "Control ID",
            "Governance Control",
            "Assessment",
            "Governance Evidence",
            "Technical Evidence",
            "Operational Evidence",
        ],
        label="Governance Control Overview",
        interactive=False,
        wrap=True,
    )

    governance_button = gr.Button(
        "Run Governance Assessment"
    )

    governance_output = gr.Textbox(
        label="Governance Assessment Report",
        lines=30
    )

    governance_button.click(
        fn=analyse_governance,
        inputs=uploaded_files,
        outputs=[
            total_controls_output,
            evidence_available_output,
            documentation_gaps_output,
            coverage_percentage_output,
            governance_table,
            governance_output,
        ],
    )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())

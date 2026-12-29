
import gradio as gr

from src.trustlens.ingestion.document_parser import parse_document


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


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())

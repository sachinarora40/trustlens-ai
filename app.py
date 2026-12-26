import gradio as gr

APP_TITLE = "TRUSTLENS AI"
APP_DESCRIPTION = (
    "Independent AI assurance and due diligence. "
    "Assess governance evidence, security posture and observed behaviour."
)

def create_assessment(
    product_name: str,
    assessment_type: str,
    business_use: str,
    scope_confirmed: bool,
):
    if not product_name.strip():
        return "Enter an AI product name to create an assessment."

    if not scope_confirmed:
        return (
            "Assessment not created. Confirm that you own the target system "
            "or have explicit written authorisation to assess it."
        )

    if not business_use.strip():
        return "Describe the intended business use before creating the assessment."

    return (
        f"### Assessment workspace created\n"
        f"- **Product:** {product_name.strip()}\n"
        f"- **Assessment type:** {assessment_type}\n"
        f"- **Business use:** {business_use.strip()}\n"
        f"- **Scope:** Authorisation confirmed\n\n"
        "**Current status:** Intake only. Governance and security engines "
        "will be added in subsequent development milestones."
    )

with gr.Blocks(title=APP_TITLE, theme=gr.themes.Soft()) as demo:
    gr.Markdown(f"# {APP_TITLE}\n### {APP_DESCRIPTION}")
    gr.Markdown(
        "> Prototype notice: this initial build creates an assessment intake "
        "record only. It does not yet perform governance or security testing."
    )

    with gr.Tab("New assessment"):
        product_name = gr.Textbox(
            label="AI product / application name",
            placeholder="Example: Customer Support AI Agent",
        )
        assessment_type = gr.Radio(
            choices=["Third-party AI product", "Internal AI application"],
            value="Third-party AI product",
            label="Assessment context",
        )
        business_use = gr.Textbox(
            label="Intended business use",
            lines=3,
            placeholder="What business process does this AI system support?",
        )
        scope_confirmed = gr.Checkbox(
            label=(
                "I own this system or have explicit authorisation to assess "
                "the specified system and test scope."
            ),
            value=False,
        )
        submit = gr.Button("Create assessment", variant="primary")
        result = gr.Markdown()
        submit.click(
            fn=create_assessment,
            inputs=[product_name, assessment_type, business_use, scope_confirmed],
            outputs=result,
        )

    with gr.Tab("About"):
        gr.Markdown(
            """
            **Assessment dimensions**
            - Governance readiness
            - AI security posture
            - Evidence confidence
            - Assessment coverage

            **Core differentiator:** Evidence-to-Behaviour Correlation.

            TRUSTLENS AI is an assessment-support prototype, not a legal
            compliance certification or a substitute for a professional audit.
            """
        )

if __name__ == "__main__":
    demo.launch()

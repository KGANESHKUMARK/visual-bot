"""
Top-level application interface.

Wraps Live (Prod) mode and Research mode in a tabbed layout.
Research mode is the original interface -- completely untouched.
Live mode is the new college-website chatbot experience.
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.interface import create_gradio_interface as _create_research_interface
from ui.live_interface import create_live_interface
from ui.live_styles import LIVE_CSS
from ui.styles import CUSTOM_CSS


def _create_dark_theme():
    """Gradio dark theme so all components render with dark backgrounds."""
    theme = gr.themes.Base(
        primary_hue="blue",
        secondary_hue="purple",
        neutral_hue="gray",
        font=gr.themes.GoogleFont("Inter"),
    )
    theme.set(
        body_background_fill="#0a0a0a",
        body_background_fill_dark="#0a0a0a",
        body_text_color="#e0e0e0",
        body_text_color_dark="#e0e0e0",
        body_text_color_subdued="#999999",
        body_text_color_subdued_dark="#999999",
        block_background_fill="#111111",
        block_background_fill_dark="#111111",
        block_border_color="rgba(255,255,255,0.08)",
        block_border_color_dark="rgba(255,255,255,0.08)",
        block_label_text_color="#cccccc",
        block_label_text_color_dark="#cccccc",
        block_label_background_fill="#1a1a1a",
        block_label_background_fill_dark="#1a1a1a",
        block_title_text_color="#e0e0e0",
        block_title_text_color_dark="#e0e0e0",
        input_background_fill="#1a1a1a",
        input_background_fill_dark="#1a1a1a",
        input_border_color="rgba(255,255,255,0.12)",
        input_border_color_dark="rgba(255,255,255,0.12)",
        input_placeholder_color="#666666",
        input_placeholder_color_dark="#666666",
        panel_background_fill="#111111",
        panel_background_fill_dark="#111111",
        panel_border_color="rgba(255,255,255,0.08)",
        panel_border_color_dark="rgba(255,255,255,0.08)",
        button_primary_background_fill="#0066FF",
        button_primary_background_fill_dark="#0066FF",
        button_primary_text_color="white",
        button_primary_text_color_dark="white",
        button_secondary_background_fill="#1a1a1a",
        button_secondary_background_fill_dark="#1a1a1a",
        button_secondary_text_color="#e0e0e0",
        button_secondary_text_color_dark="#e0e0e0",
        button_secondary_border_color="rgba(255,255,255,0.12)",
        button_secondary_border_color_dark="rgba(255,255,255,0.12)",
        border_color_primary="rgba(255,255,255,0.1)",
        border_color_primary_dark="rgba(255,255,255,0.1)",
        background_fill_primary="#111111",
        background_fill_primary_dark="#111111",
        background_fill_secondary="#0a0a0a",
        background_fill_secondary_dark="#0a0a0a",
    )
    return theme


def create_app_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory) -> gr.Blocks:
    """
    Create the full application with Live and Research mode tabs.

    - Live Mode:     College website with integrated chatbot (production look).
    - Research Mode: Original interface with Basic/Advanced sub-modes.

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage

    Returns:
        Gradio Blocks interface
    """

    combined_css = CUSTOM_CSS + "\n" + LIVE_CSS
    theme = _create_dark_theme()

    with gr.Blocks(
        title="Vivekanandha Visual Intelligence Platform",
    ) as demo:

        with gr.Tabs(elem_classes="main-tabs"):

            with gr.Tab("Live", id="live"):
                create_live_interface(vqa_engine, session_memory)

            with gr.Tab("Research", id="research"):
                _build_research_tab(vqa_engine, session_memory)

    return demo, theme, combined_css


def _build_research_tab(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Embed the existing Research mode interface inside a tab.

    This reuses all existing components, event handlers, and wiring
    from ui/interface.py without any modifications.
    """
    from ui.components import (
        create_header, create_mode_selector, create_basic_instructions,
        create_footer, create_advanced_capabilities
    )
    from ui.event_handlers import create_event_handlers
    from config.constants import QUESTION_TYPES

    handlers = create_event_handlers(vqa_engine, session_memory)

    session_id = gr.State(value=session_memory.create_session())
    mode_state = gr.State(value="Basic")

    create_header()

    with gr.Row():
        mode_selector = create_mode_selector()

    basic_instructions = create_basic_instructions()

    with gr.Row():
        with gr.Column(scale=1):
            with gr.Group():
                gr.Markdown("### Upload Image")
                image_input = gr.Image(
                    type="pil",
                    label="Drag and drop or click to upload",
                    height=400
                )
                upload_status = gr.Textbox(
                    label="Status",
                    interactive=False,
                    lines=1
                )
                upload_btn = gr.Button("Upload Image", variant="primary", size="lg")

                gr.Markdown("#### Suggested Visual Topics (Guidance Only)")
                gr.Markdown("*Click a topic to prefill your question. These are suggestions, not exhaustive object lists.*")

                with gr.Row():
                    topic_btn_1 = gr.Button("", visible=False, size="sm")
                    topic_btn_2 = gr.Button("", visible=False, size="sm")
                    topic_btn_3 = gr.Button("", visible=False, size="sm")
                    topic_btn_4 = gr.Button("", visible=False, size="sm")

        with gr.Column(scale=1):
            with gr.Group():
                gr.Markdown("### Ask Questions")
                chatbot = gr.Chatbot(
                    label="Conversation History",
                    height=400,
                    autoscroll=False
                )
                question_input = gr.Textbox(
                    label="Your Question",
                    placeholder="Ask a question about the uploaded image...",
                    lines=2
                )

                with gr.Row():
                    submit_btn = gr.Button("Ask Question", variant="primary", size="lg")
                    reset_btn_basic = gr.Button("Reset All", variant="secondary", size="lg")

    with gr.Group(visible=False) as advanced_panel:
        gr.Markdown("## Advanced Controls & Metadata")

        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### Question Type Selector (Guidance)")
                question_type = gr.Dropdown(
                    choices=QUESTION_TYPES,
                    label="Select Question Type",
                    info="This is for guidance only. It does not change AI logic.",
                    value=QUESTION_TYPES[0]
                )

            with gr.Column(scale=1):
                gr.Markdown("### Session Metadata")
                session_metadata = gr.Markdown(
                    "**Session ID:** Not initialized\n**Image Loaded:** No\n**Conversation Turns:** 0"
                )
                refresh_metadata_btn = gr.Button("Refresh Metadata", size="sm")

        with gr.Row():
            create_advanced_capabilities()

        with gr.Row():
            gr.Markdown("### Reset Controls")
        with gr.Row():
            clear_chat_btn = gr.Button("Clear Chat Only", variant="secondary")
            remove_image_btn = gr.Button("Remove Image Only", variant="secondary")
            full_reset_btn = gr.Button("Full Reset (Image + Chat)", variant="stop")

    create_footer()

    # ---- Wire events (identical to ui/interface.py) ----

    mode_selector.change(
        fn=handlers["toggle_mode"],
        inputs=[mode_selector],
        outputs=[advanced_panel, basic_instructions, reset_btn_basic]
    )

    upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[image_input, session_id],
        outputs=[upload_status, topic_btn_1, topic_btn_2, topic_btn_3, topic_btn_4]
    )

    for chip in [topic_btn_1, topic_btn_2, topic_btn_3, topic_btn_4]:
        chip.click(
            fn=handlers["topic_click"],
            inputs=[chip],
            outputs=[question_input]
        )

    submit_btn.click(
        fn=handlers["ask_question"],
        inputs=[question_input, session_id],
        outputs=[chatbot, question_input]
    )

    question_input.submit(
        fn=handlers["ask_question"],
        inputs=[question_input, session_id],
        outputs=[chatbot, question_input]
    )

    question_type.change(
        fn=handlers["question_type_change"],
        inputs=[question_type],
        outputs=[question_input]
    )

    refresh_metadata_btn.click(
        fn=handlers["refresh_metadata"],
        inputs=[session_id],
        outputs=[session_metadata]
    )

    clear_chat_btn.click(
        fn=handlers["clear_chat"],
        inputs=[session_id],
        outputs=[upload_status, chatbot]
    )

    remove_image_btn.click(
        fn=handlers["remove_image"],
        inputs=[session_id],
        outputs=[upload_status, image_input]
    )

    full_reset_btn.click(
        fn=handlers["full_reset"],
        inputs=[session_id],
        outputs=[upload_status, chatbot, image_input, topic_btn_1, topic_btn_2, topic_btn_3, topic_btn_4]
    )

    reset_btn_basic.click(
        fn=handlers["basic_reset"],
        inputs=[session_id],
        outputs=[upload_status, chatbot, image_input]
    )

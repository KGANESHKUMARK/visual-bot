"""
Live/Prod mode interface - College website with integrated chatbot.
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.live_components import (
    create_live_hero, create_live_features,
    create_live_chat_header, create_live_footer
)
from ui.live_event_handlers import create_live_event_handlers


def create_live_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Build the Live/Prod mode interface inside a parent Gradio context.

    This creates a college-style landing page with an integrated
    chatbot section for image upload and visual question answering.

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage

    Returns:
        Dictionary of Gradio components that need external wiring (none currently)
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)

    live_session_id = gr.State(value=session_memory.create_session())

    with gr.Column(elem_classes="live-mode-container"):

        create_live_hero()

        create_live_features()

        gr.HTML('<div class="chat-section">')
        create_live_chat_header()

        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown("#### Upload Image")
                live_image = gr.Image(
                    type="pil",
                    label="Drag and drop or click to upload",
                    height=320,
                    elem_classes="live-upload-area"
                )
                live_upload_status = gr.Textbox(
                    label="Status",
                    interactive=False,
                    lines=1,
                    elem_classes="live-status"
                )
                live_upload_btn = gr.Button(
                    "Upload Image",
                    variant="primary",
                    size="lg",
                    elem_classes="live-send-btn"
                )

                gr.Markdown(
                    "**Suggested Topics** -- click to prefill your question",
                    visible=True
                )
                with gr.Row():
                    live_chip_1 = gr.Button("", visible=False, size="sm", elem_classes="live-topic-chip")
                    live_chip_2 = gr.Button("", visible=False, size="sm", elem_classes="live-topic-chip")
                    live_chip_3 = gr.Button("", visible=False, size="sm", elem_classes="live-topic-chip")
                    live_chip_4 = gr.Button("", visible=False, size="sm", elem_classes="live-topic-chip")

            with gr.Column(scale=3):
                gr.Markdown("#### Conversation")
                live_chatbot = gr.Chatbot(
                    label="Chat",
                    height=380,
                    elem_classes="live-chatbot"
                )
                live_question = gr.Textbox(
                    label="Your Question",
                    placeholder="Ask anything about the uploaded image...",
                    lines=2,
                    elem_classes="live-input-area"
                )
                with gr.Row():
                    live_send_btn = gr.Button(
                        "Send",
                        variant="primary",
                        size="lg",
                        elem_classes="live-send-btn"
                    )
                    live_reset_btn = gr.Button(
                        "New Conversation",
                        variant="secondary",
                        size="lg",
                        elem_classes="live-reset-btn"
                    )

        gr.HTML('</div>')

        create_live_footer()

    # ---- Wire events ----

    live_upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[live_image, live_session_id],
        outputs=[live_upload_status, live_chip_1, live_chip_2, live_chip_3, live_chip_4]
    )

    live_send_btn.click(
        fn=handlers["ask_question"],
        inputs=[live_question, live_session_id],
        outputs=[live_chatbot, live_question]
    )

    live_question.submit(
        fn=handlers["ask_question"],
        inputs=[live_question, live_session_id],
        outputs=[live_chatbot, live_question]
    )

    for chip in [live_chip_1, live_chip_2, live_chip_3, live_chip_4]:
        chip.click(
            fn=handlers["topic_click"],
            inputs=[chip],
            outputs=[live_question]
        )

    live_reset_btn.click(
        fn=handlers["reset"],
        inputs=[live_session_id],
        outputs=[
            live_upload_status, live_chatbot, live_image,
            live_chip_1, live_chip_2, live_chip_3, live_chip_4
        ]
    )

"""Vivekanandha - V-Bot floating chatbot."""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from services.question_handler import process_question, handle_image_upload
from utils.formatters import format_history_for_chatbot
from ui.live_components_vivekanandha import (
    create_hero_section, create_leadership_section, create_rankings_section,
    create_institutions_section, create_events_section, create_links_section,
    create_digital_services, create_contact_section, create_footer
)

FAQS = [
    "What is in this image?",
    "What is happening in the image?",
    "Describe the scene",
    "What colors are visible?",
    "Main subject?",
    "Any text?",
    "How many objects?",
]


def create_live_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    sid = gr.State(value=session_memory.create_session())

    # Main content column (no V-Bot button inside)
    with gr.Column(elem_classes="live-mode-container"):
        create_hero_section()
        create_leadership_section()
        create_rankings_section()
        create_institutions_section()
        create_events_section()
        create_links_section()
        create_digital_services()
        create_contact_section()
        create_footer()

    # Floating V-Bot button (OUTSIDE main content)
    open_btn = gr.Button(
        "", elem_id="floating-chat-btn",
        elem_classes="chatbot-float-btn", variant="primary"
    )

    # Chat modal (OUTSIDE main content)
    with gr.Column(visible=False, elem_id="chatbot-modal",
                   elem_classes="chatbot-popup") as modal:

            # Compact header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("<div style='flex:1'>"
                        "<strong style='font-size:0.95rem'>V-Bot</strong>"
                        "<span style='opacity:0.6;font-size:0.75rem;margin-left:6px'>Visual AI</span>"
                        "</div>")
                close_btn = gr.Button("x", elem_classes="chatbot-popup-close", size="sm")

            # Body
            with gr.Column(elem_classes="chatbot-popup-content"):

                # Image upload - compact, auto-uploads on select
                img = gr.Image(type="pil", label="", show_label=False,
                               height=120, interactive=True,
                               elem_classes="modal-image-upload")
                status = gr.Textbox(label="", show_label=False, interactive=False,
                                    lines=1, value="", visible=False,
                                    elem_classes="modal-status-box")

                # Chat history - takes most space
                chatbot = gr.Chatbot(height=260, elem_classes="modal-chatbot",
                                     buttons=["copy"], autoscroll=False)

                # Toggleable suggestion pills
                with gr.Column(visible=False, elem_classes="faq-panel") as faq_panel:
                    with gr.Row(elem_classes="faq-row"):
                        faq_btns = []
                        for faq_text in FAQS:
                            btn = gr.Button(faq_text, size="sm", elem_classes="faq-pill")
                            faq_btns.append(btn)

                # Input row: ? toggle + textbox + Send
                with gr.Row(elem_classes="chat-input-row"):
                    hint_btn = gr.Button("?", size="sm", elem_classes="hint-toggle-btn")
                    question = gr.Textbox(label="", show_label=False,
                                          placeholder="Ask about the image...",
                                          lines=1, elem_classes="modal-question-input",
                                          scale=5)
                    send_btn = gr.Button("Send", variant="primary", size="sm",
                                         elem_classes="modal-send-btn", scale=1)

    # === EVENTS ===

    open_btn.click(fn=lambda: gr.update(visible=True), outputs=[modal])
    close_btn.click(fn=lambda: gr.update(visible=False), outputs=[modal])

    # Auto-upload when image is selected (no separate button)
    def auto_upload(image, session_id):
        if image is None:
            return gr.update(value="", visible=False)
        result = handle_image_upload(session_memory, session_id, image)
        return gr.update(value=result, visible=True)

    img.change(fn=auto_upload, inputs=[img, sid], outputs=[status])

    def do_ask(q, session_id):
        if not q or not q.strip():
            return gr.update(), ""
        answer, history = process_question(vqa_engine, session_memory, session_id, q)
        return format_history_for_chatbot(history), ""

    send_btn.click(fn=do_ask, inputs=[question, sid], outputs=[chatbot, question])
    question.submit(fn=do_ask, inputs=[question, sid], outputs=[chatbot, question])

    # ? button toggles suggestion panel
    faq_visible = gr.State(value=False)

    def toggle_faq(visible):
        new_visible = not visible
        return gr.update(visible=new_visible), new_visible

    hint_btn.click(fn=toggle_faq, inputs=[faq_visible],
                   outputs=[faq_panel, faq_visible])

    # Each FAQ pill fills input and hides panel
    for i, btn in enumerate(faq_btns):
        def make_click(idx):
            def on_click():
                return FAQS[idx], gr.update(visible=False), False
            return on_click
        btn.click(fn=make_click(i), outputs=[question, faq_panel, faq_visible])

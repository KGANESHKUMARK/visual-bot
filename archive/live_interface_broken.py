"""
Live/Prod mode interface - Real college website with floating chatbot assistant.
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.live_components import (
    create_college_hero, create_about_section,
    create_programs_section, create_contact_section, create_college_footer
)
from ui.live_event_handlers import create_live_event_handlers, FAQ_QUESTIONS


def create_live_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Build the Live/Prod mode interface - college website with floating chatbot.

    Layout:
    - Full college website content (hero, about, programs, contact)
    - Floating chat icon in bottom-right corner
    - Popup chatbot window with FAQs, image upload, and chat

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())
    chatbot_visible = gr.State(value=False)

    with gr.Column(elem_classes="live-mode-container"):

        # College Website Content
        create_college_hero()
        create_about_section()
        create_programs_section()
        create_contact_section()
        create_college_footer()

        # Floating Chatbot Button (bottom-right corner)
        float_btn = gr.Button(
            "💬",
            elem_classes="chatbot-float-btn",
            size="lg"
        )

        # Chatbot Popup Modal (hidden by default)
        with gr.Column(visible=False, elem_classes="chatbot-popup") as chatbot_popup:
            
            # Popup Header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("<h3>Visual AI Assistant</h3>")
                close_btn = gr.Button("×", elem_classes="chatbot-popup-close", size="sm")

            # FAQ Section
            with gr.Column(elem_classes="faq-section"):
                gr.HTML("<h4>Frequently Asked Questions</h4>")
                with gr.Row():
                    faq_btn_1 = gr.Button(FAQ_QUESTIONS[0], elem_classes="faq-chip", size="sm")
                    faq_btn_2 = gr.Button(FAQ_QUESTIONS[1], elem_classes="faq-chip", size="sm")
                    faq_btn_3 = gr.Button(FAQ_QUESTIONS[2], elem_classes="faq-chip", size="sm")
                with gr.Row():
                    faq_btn_4 = gr.Button(FAQ_QUESTIONS[3], elem_classes="faq-chip", size="sm")
                    faq_btn_5 = gr.Button(FAQ_QUESTIONS[4], elem_classes="faq-chip", size="sm")
                    faq_btn_6 = gr.Button(FAQ_QUESTIONS[5], elem_classes="faq-chip", size="sm")

            # Chat Content Area
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Image Upload Section
                with gr.Column(elem_classes="popup-upload-section"):
                    gr.HTML("<h4>Upload Image</h4>")
                    popup_image = gr.Image(
                        type="pil",
                        label="",
                        height=180,
                        show_label=False
                    )
                    popup_upload_btn = gr.Button("Upload", variant="primary", size="sm")
                    popup_status = gr.Textbox(
                        label="",
                        show_label=False,
                        interactive=False,
                        lines=1,
                        placeholder="Upload an image to start..."
                    )

                # Topic Suggestions
                gr.HTML("<p style='font-size: 0.85em; color: #5a6275; margin: 8px 0;'>Suggested topics:</p>")
                with gr.Row():
                    popup_chip_1 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                    popup_chip_2 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                with gr.Row():
                    popup_chip_3 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                    popup_chip_4 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")

                # Chat History
                popup_chatbot = gr.Chatbot(
                    label="",
                    show_label=False,
                    height=200,
                    elem_classes="popup-chatbot"
                )

            # Input Area (at bottom of popup)
            with gr.Column(elem_classes="popup-input-area"):
                popup_question = gr.Textbox(
                    label="",
                    show_label=False,
                    placeholder="Ask a question about the image...",
                    lines=2
                )
                popup_send_btn = gr.Button("Send", elem_classes="popup-send-btn")

    # ---- Wire Events ----

    # Toggle chatbot popup
    float_btn.click(
        fn=handlers["open_chatbot"],
        outputs=[chatbot_popup]
    )

    close_btn.click(
        fn=handlers["close_chatbot"],
        outputs=[chatbot_popup]
    )

    # FAQ clicks - prefill question
    for faq_btn in [faq_btn_1, faq_btn_2, faq_btn_3, faq_btn_4, faq_btn_5, faq_btn_6]:
        faq_btn.click(
            fn=handlers["faq_click"],
            inputs=[faq_btn],
            outputs=[popup_question]
        )

    # Image upload
    popup_upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[popup_image, live_session_id],
        outputs=[popup_status, popup_chip_1, popup_chip_2, popup_chip_3, popup_chip_4]
    )

    # Topic chip clicks
    for chip in [popup_chip_1, popup_chip_2, popup_chip_3, popup_chip_4]:
        chip.click(
            fn=handlers["topic_click"],
            inputs=[chip],
            outputs=[popup_question]
        )

    # Send question
    popup_send_btn.click(
        fn=handlers["ask_question"],
        inputs=[popup_question, live_session_id],
        outputs=[popup_chatbot, popup_question]
    )

    popup_question.submit(
        fn=handlers["ask_question"],
        inputs=[popup_question, live_session_id],
        outputs=[popup_chatbot, popup_question]
    )

"""
Live/Prod mode interface - Real college website with floating chatbot assistant.
Simplified and working version.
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

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())

    with gr.Column(elem_classes="live-mode-container"):

        # ===== COLLEGE WEBSITE CONTENT =====
        create_college_hero()
        create_about_section()
        create_programs_section()
        create_contact_section()
        create_college_footer()

        # ===== FLOATING CHATBOT BUTTON =====
        float_btn = gr.Button(
            "💬",
            elem_classes="chatbot-float-btn",
            size="lg"
        )

        # ===== CHATBOT POPUP MODAL (HIDDEN BY DEFAULT) =====
        with gr.Column(visible=False, elem_classes="chatbot-popup") as chatbot_popup:
            
            # --- Popup Header ---
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("<h3>🤖 Visual AI Assistant</h3>")
                close_btn = gr.Button("×", elem_classes="chatbot-popup-close", size="sm")

            # --- FAQ Section ---
            with gr.Column(elem_classes="faq-section"):
                gr.HTML("<h4>Quick Questions</h4>")
                with gr.Row():
                    faq_btn_1 = gr.Button(FAQ_QUESTIONS[0], elem_classes="faq-chip", size="sm")
                    faq_btn_2 = gr.Button(FAQ_QUESTIONS[1], elem_classes="faq-chip", size="sm")
                with gr.Row():
                    faq_btn_3 = gr.Button(FAQ_QUESTIONS[2], elem_classes="faq-chip", size="sm")
                    faq_btn_4 = gr.Button(FAQ_QUESTIONS[3], elem_classes="faq-chip", size="sm")
                with gr.Row():
                    faq_btn_5 = gr.Button(FAQ_QUESTIONS[4], elem_classes="faq-chip", size="sm")
                    faq_btn_6 = gr.Button(FAQ_QUESTIONS[5], elem_classes="faq-chip", size="sm")

            # --- Chat Content Area ---
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Image Upload
                gr.HTML("<h4 style='margin: 0 0 8px 0; font-size: 0.9em; color: #1a1a2e;'>📸 Upload Image</h4>")
                popup_image = gr.Image(
                    type="pil",
                    label="",
                    height=160,
                    show_label=False
                )
                
                with gr.Row():
                    popup_upload_btn = gr.Button("Upload Image", variant="primary", size="sm", scale=1)
                    popup_status = gr.Textbox(
                        label="",
                        show_label=False,
                        interactive=False,
                        lines=1,
                        placeholder="No image uploaded",
                        scale=2
                    )

                # Topic Suggestions (hidden until image uploaded)
                with gr.Column(visible=True) as topic_section:
                    gr.HTML("<p style='font-size: 0.8em; color: #5a6275; margin: 12px 0 6px 0;'>💡 Suggested topics (click to ask):</p>")
                    with gr.Row():
                        popup_chip_1 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                        popup_chip_2 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                    with gr.Row():
                        popup_chip_3 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")
                        popup_chip_4 = gr.Button("", visible=False, size="sm", elem_classes="faq-chip")

                # Chat History
                gr.HTML("<h4 style='margin: 16px 0 8px 0; font-size: 0.9em; color: #1a1a2e;'>💬 Conversation</h4>")
                popup_chatbot = gr.Chatbot(
                    label="",
                    show_label=False,
                    height=180,
                    elem_classes="popup-chatbot"
                )

            # --- Input Area (Bottom of Popup) ---
            with gr.Column(elem_classes="popup-input-area"):
                popup_question = gr.Textbox(
                    label="",
                    show_label=False,
                    placeholder="Type your question here...",
                    lines=2
                )
                popup_send_btn = gr.Button("Send Question", elem_classes="popup-send-btn", variant="primary")

    # ===== WIRE EVENTS =====

    # Open/Close chatbot
    float_btn.click(
        fn=handlers["open_chatbot"],
        outputs=[chatbot_popup]
    )

    close_btn.click(
        fn=handlers["close_chatbot"],
        outputs=[chatbot_popup]
    )

    # FAQ clicks - directly set question text
    faq_btn_1.click(lambda: FAQ_QUESTIONS[0], outputs=[popup_question])
    faq_btn_2.click(lambda: FAQ_QUESTIONS[1], outputs=[popup_question])
    faq_btn_3.click(lambda: FAQ_QUESTIONS[2], outputs=[popup_question])
    faq_btn_4.click(lambda: FAQ_QUESTIONS[3], outputs=[popup_question])
    faq_btn_5.click(lambda: FAQ_QUESTIONS[4], outputs=[popup_question])
    faq_btn_6.click(lambda: FAQ_QUESTIONS[5], outputs=[popup_question])

    # Image upload
    popup_upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[popup_image, live_session_id],
        outputs=[popup_status, popup_chip_1, popup_chip_2, popup_chip_3, popup_chip_4]
    )

    # Topic chip clicks
    popup_chip_1.click(
        fn=handlers["topic_click"],
        inputs=[popup_chip_1],
        outputs=[popup_question]
    )
    popup_chip_2.click(
        fn=handlers["topic_click"],
        inputs=[popup_chip_2],
        outputs=[popup_question]
    )
    popup_chip_3.click(
        fn=handlers["topic_click"],
        inputs=[popup_chip_3],
        outputs=[popup_question]
    )
    popup_chip_4.click(
        fn=handlers["topic_click"],
        inputs=[popup_chip_4],
        outputs=[popup_question]
    )

    # Send question (button click)
    popup_send_btn.click(
        fn=handlers["ask_question"],
        inputs=[popup_question, live_session_id],
        outputs=[popup_chatbot, popup_question]
    )

    # Send question (Enter key)
    popup_question.submit(
        fn=handlers["ask_question"],
        inputs=[popup_question, live_session_id],
        outputs=[popup_chatbot, popup_question]
    )

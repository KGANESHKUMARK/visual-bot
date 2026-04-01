"""
Live/Prod mode interface - Modern professional floating chatbot design.
Clean, minimal, and highly functional.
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
    Build Live mode with modern professional floating chatbot.
    
    Design principles:
    - Clean and minimal
    - Smooth animations
    - Professional color scheme
    - Intuitive user flow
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

        # ===== MODERN FLOATING BUTTON =====
        with gr.Row(elem_classes="floating-chat-trigger"):
            chat_trigger_btn = gr.Button(
                "",
                elem_id="floating-chat-btn",
                elem_classes="chatbot-float-btn",
                variant="primary"
            )

        # ===== MODERN CHATBOT MODAL =====
        with gr.Column(visible=False, elem_id="chatbot-modal", elem_classes="chatbot-popup") as chatbot_modal:
            
            # Header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("""
                <div style='flex: 1;'>
                    <h3 style='margin: 0; font-size: 1.25em; font-weight: 700;'>Visual AI Assistant</h3>
                    <p style='margin: 6px 0 0 0; font-size: 0.9em; opacity: 0.95;'>
                        Ask questions about any image
                    </p>
                </div>
                """)
                close_modal_btn = gr.Button("✕", elem_classes="chatbot-popup-close", size="sm")

            # Content
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Quick Start Guide
                gr.HTML("""
                <div style='background: white; padding: 16px; border-radius: 12px; margin-bottom: 20px; 
                            border: 1px solid #e2e8f0;'>
                    <h4 style='margin: 0 0 12px 0; font-size: 0.95em; color: #6366f1; font-weight: 600;'>
                        🚀 Quick Start
                    </h4>
                    <ol style='margin: 0; padding-left: 20px; color: #64748b; font-size: 0.9em; line-height: 1.8;'>
                        <li>Upload an image below</li>
                        <li>Click a suggested question or type your own</li>
                        <li>Get instant AI-powered answers</li>
                    </ol>
                </div>
                """)
                
                # Image Upload
                with gr.Group():
                    gr.Markdown("### 📸 Upload Image")
                    
                    modal_image = gr.Image(
                        type="pil",
                        label="",
                        height=200,
                        show_label=False,
                        elem_classes="modal-image-upload",
                        interactive=True
                    )
                    
                    modal_upload_btn = gr.Button(
                        "📤 Upload & Analyze Image",
                        variant="primary",
                        size="lg",
                        elem_classes="modal-upload-btn"
                    )
                    
                    modal_status = gr.Markdown(
                        "*Select an image, then click 'Upload & Analyze Image'*",
                        elem_classes="modal-status-text"
                    )

                # Quick Questions
                with gr.Group():
                    gr.Markdown("### 💡 Quick Questions")
                    
                    with gr.Row():
                        faq_label_1 = gr.Button("🔍 " + FAQ_QUESTIONS[0], size="sm", elem_classes="faq-label")
                        faq_label_2 = gr.Button("🎯 " + FAQ_QUESTIONS[1], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_3 = gr.Button("🎨 " + FAQ_QUESTIONS[2], size="sm", elem_classes="faq-label")
                        faq_label_4 = gr.Button("📝 " + FAQ_QUESTIONS[3], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_5 = gr.Button("📄 " + FAQ_QUESTIONS[4], size="sm", elem_classes="faq-label")
                        faq_label_6 = gr.Button("🎬 " + FAQ_QUESTIONS[5], size="sm", elem_classes="faq-label")
                    
                    # Dynamic topics
                    with gr.Column(visible=True):
                        gr.Markdown("**Suggested Topics:**")
                        with gr.Row():
                            topic_label_1 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_2 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                        with gr.Row():
                            topic_label_3 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_4 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")

                # Conversation
                with gr.Group():
                    gr.Markdown("### 💬 Conversation")
                    
                    modal_chatbot = gr.Chatbot(
                        label="",
                        show_label=False,
                        height=260,
                        elem_classes="modal-chatbot",
                        show_copy_button=True,
                        bubble_full_width=False
                    )
                    
                    modal_question = gr.Textbox(
                        label="Your Question",
                        show_label=True,
                        placeholder="Type your question here...",
                        lines=3,
                        elem_classes="modal-question-input",
                        max_lines=5
                    )
                    
                    modal_send_btn = gr.Button(
                        "📤 Send Question",
                        variant="primary",
                        size="lg",
                        elem_classes="modal-send-btn"
                    )

    # ===== EVENTS =====

    def open_modal():
        return gr.update(visible=True)
    
    def close_modal():
        return gr.update(visible=False)

    chat_trigger_btn.click(fn=open_modal, outputs=[chatbot_modal])
    close_modal_btn.click(fn=close_modal, outputs=[chatbot_modal])

    # FAQ clicks
    faq_label_1.click(lambda: FAQ_QUESTIONS[0], outputs=[modal_question])
    faq_label_2.click(lambda: FAQ_QUESTIONS[1], outputs=[modal_question])
    faq_label_3.click(lambda: FAQ_QUESTIONS[2], outputs=[modal_question])
    faq_label_4.click(lambda: FAQ_QUESTIONS[3], outputs=[modal_question])
    faq_label_5.click(lambda: FAQ_QUESTIONS[4], outputs=[modal_question])
    faq_label_6.click(lambda: FAQ_QUESTIONS[5], outputs=[modal_question])

    # Upload with status
    def upload_with_status(image, session_id):
        if image is None:
            return "⚠️ **Please select an image first**", gr.update(), gr.update(), gr.update(), gr.update()
        
        status, chip1, chip2, chip3, chip4 = handlers["upload_image"](image, session_id)
        return f"✅ **{status}**", chip1, chip2, chip3, chip4

    modal_upload_btn.click(
        fn=upload_with_status,
        inputs=[modal_image, live_session_id],
        outputs=[modal_status, topic_label_1, topic_label_2, topic_label_3, topic_label_4]
    )

    # Topic clicks
    topic_label_1.click(fn=handlers["topic_click"], inputs=[topic_label_1], outputs=[modal_question])
    topic_label_2.click(fn=handlers["topic_click"], inputs=[topic_label_2], outputs=[modal_question])
    topic_label_3.click(fn=handlers["topic_click"], inputs=[topic_label_3], outputs=[modal_question])
    topic_label_4.click(fn=handlers["topic_click"], inputs=[topic_label_4], outputs=[modal_question])

    # Send question
    modal_send_btn.click(
        fn=handlers["ask_question"],
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )

    modal_question.submit(
        fn=handlers["ask_question"],
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )

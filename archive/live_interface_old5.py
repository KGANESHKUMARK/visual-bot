"""
Premium 2026 UI/UX - Apple/Stripe/Linear inspired floating chatbot
Minimal, elegant, highly functional
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.live_components_premium import (
    create_college_hero, create_about_section,
    create_programs_section, create_contact_section, create_college_footer
)
from ui.live_event_handlers import create_live_event_handlers, FAQ_QUESTIONS


def create_live_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Premium 2026 floating chatbot with modern college website.
    
    Design: Apple polish + Stripe clarity + Linear motion
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())

    with gr.Column(elem_classes="live-mode-container"):

        # ===== MODERN COLLEGE WEBSITE =====
        create_college_hero()
        create_about_section()
        create_programs_section()
        create_contact_section()
        create_college_footer()

        # ===== PREMIUM FLOATING BUTTON (Bottom-Right Only) =====
        with gr.Row(elem_classes="floating-chat-trigger"):
            chat_trigger_btn = gr.Button(
                "",
                elem_id="floating-chat-btn",
                elem_classes="chatbot-float-btn",
                variant="primary"
            )

        # ===== PREMIUM MODAL (Apple Style) =====
        with gr.Column(visible=False, elem_id="chatbot-modal", elem_classes="chatbot-popup") as chatbot_modal:
            
            # Header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("""
                <div style='flex: 1;'>
                    <h3>Visual AI Assistant</h3>
                    <p>Intelligent image analysis powered by AI</p>
                </div>
                """)
                close_modal_btn = gr.Button("✕", elem_classes="chatbot-popup-close", size="sm")

            # Content
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Quick Guide
                gr.HTML("""
                <div style='background: rgba(0, 102, 255, 0.05); padding: 16px; border-radius: 12px; 
                            margin-bottom: 20px; border: 1px solid rgba(0, 102, 255, 0.1);'>
                    <p style='margin: 0; color: rgba(255, 255, 255, 0.7); font-size: 0.9rem; line-height: 1.6;'>
                        <strong style='color: rgba(255, 255, 255, 0.9);'>How it works:</strong><br>
                        1. Upload your image<br>
                        2. Choose a question or type your own<br>
                        3. Get instant AI-powered insights
                    </p>
                </div>
                """)
                
                # Upload Section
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
                        "Upload & Analyze",
                        variant="primary",
                        size="lg",
                        elem_classes="modal-upload-btn"
                    )
                    
                    modal_status = gr.Markdown(
                        "*Select an image to begin*",
                        elem_classes="modal-status-text"
                    )

                # Quick Questions
                with gr.Group():
                    gr.Markdown("### 💡 Quick Questions")
                    
                    with gr.Row():
                        faq_label_1 = gr.Button(FAQ_QUESTIONS[0], size="sm", elem_classes="faq-label")
                        faq_label_2 = gr.Button(FAQ_QUESTIONS[1], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_3 = gr.Button(FAQ_QUESTIONS[2], size="sm", elem_classes="faq-label")
                        faq_label_4 = gr.Button(FAQ_QUESTIONS[3], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_5 = gr.Button(FAQ_QUESTIONS[4], size="sm", elem_classes="faq-label")
                        faq_label_6 = gr.Button(FAQ_QUESTIONS[5], size="sm", elem_classes="faq-label")
                    
                    # Dynamic topics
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
                        height=240,
                        elem_classes="modal-chatbot",
                        show_copy_button=True,
                        bubble_full_width=False
                    )
                    
                    modal_question = gr.Textbox(
                        label="Your Question",
                        show_label=True,
                        placeholder="Ask anything about the image...",
                        lines=2,
                        elem_classes="modal-question-input",
                        max_lines=4
                    )
                    
                    modal_send_btn = gr.Button(
                        "Send",
                        variant="primary",
                        size="lg",
                        elem_classes="modal-send-btn"
                    )

    # ===== EVENTS =====

    chat_trigger_btn.click(
        fn=lambda: gr.update(visible=True),
        outputs=[chatbot_modal]
    )
    
    close_modal_btn.click(
        fn=lambda: gr.update(visible=False),
        outputs=[chatbot_modal]
    )

    # FAQ clicks
    faq_label_1.click(lambda: FAQ_QUESTIONS[0], outputs=[modal_question])
    faq_label_2.click(lambda: FAQ_QUESTIONS[1], outputs=[modal_question])
    faq_label_3.click(lambda: FAQ_QUESTIONS[2], outputs=[modal_question])
    faq_label_4.click(lambda: FAQ_QUESTIONS[3], outputs=[modal_question])
    faq_label_5.click(lambda: FAQ_QUESTIONS[4], outputs=[modal_question])
    faq_label_6.click(lambda: FAQ_QUESTIONS[5], outputs=[modal_question])

    # Upload
    def upload_with_status(image, session_id):
        if image is None:
            return "⚠️ Please select an image", gr.update(), gr.update(), gr.update(), gr.update()
        status, c1, c2, c3, c4 = handlers["upload_image"](image, session_id)
        return f"✅ {status}", c1, c2, c3, c4

    modal_upload_btn.click(
        fn=upload_with_status,
        inputs=[modal_image, live_session_id],
        outputs=[modal_status, topic_label_1, topic_label_2, topic_label_3, topic_label_4]
    )

    # Topics
    topic_label_1.click(fn=handlers["topic_click"], inputs=[topic_label_1], outputs=[modal_question])
    topic_label_2.click(fn=handlers["topic_click"], inputs=[topic_label_2], outputs=[modal_question])
    topic_label_3.click(fn=handlers["topic_click"], inputs=[topic_label_3], outputs=[modal_question])
    topic_label_4.click(fn=handlers["topic_click"], inputs=[topic_label_4], outputs=[modal_question])

    # Send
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

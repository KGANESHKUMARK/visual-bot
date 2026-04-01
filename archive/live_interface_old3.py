"""
Live/Prod mode interface - Animated floating chatbot with waving hand.
Simplified upload flow: click input field with upload icon → upload image → ask question.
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
    Build Live mode with animated floating chatbot.
    
    Features:
    - Waving hand 👋 with "Hi!" badge
    - Pulse and bounce animations
    - Clean upload flow with icon in input field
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

        # ===== ANIMATED FLOATING BUTTON (Waving Hand + Hi!) =====
        with gr.Row(elem_classes="floating-chat-trigger"):
            chat_trigger_btn = gr.Button(
                "",  # Empty - CSS will add waving hand
                elem_id="floating-chat-btn",
                elem_classes="chatbot-float-btn",
                variant="primary"
            )

        # ===== CHATBOT MODAL (HIDDEN BY DEFAULT) =====
        with gr.Column(visible=False, elem_id="chatbot-modal", elem_classes="chatbot-popup") as chatbot_modal:
            
            # Modal Header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("""
                <div style='flex: 1;'>
                    <h3 style='margin: 0; font-size: 1.2em;'>👋 Hi! I'm Your Visual AI Assistant</h3>
                    <p style='margin: 4px 0 0 0; font-size: 0.9em; opacity: 0.95;'>
                        Upload an image and ask me anything about it!
                    </p>
                </div>
                """)
                close_modal_btn = gr.Button("✕", elem_classes="chatbot-popup-close", size="sm")

            # Modal Content
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Welcome Message
                gr.HTML("""
                <div style='background: linear-gradient(135deg, rgba(26, 35, 126, 0.05) 0%, rgba(0, 131, 143, 0.05) 100%);
                            padding: 16px; border-radius: 12px; margin-bottom: 20px; border-left: 4px solid #00838f;'>
                    <p style='margin: 0; font-size: 0.95em; color: #1a1a2e; line-height: 1.6;'>
                        <strong>How it works:</strong><br>
                        1️⃣ Upload your image below<br>
                        2️⃣ Click a suggested question or type your own<br>
                        3️⃣ Get instant AI-powered answers!
                    </p>
                </div>
                """)
                
                # Image Upload Section (Compact)
                with gr.Group():
                    gr.Markdown("### 📸 Upload Your Image")
                    
                    with gr.Row():
                        modal_image = gr.Image(
                            type="pil",
                            label="",
                            height=220,
                            show_label=False,
                            elem_classes="modal-image-upload",
                            interactive=True,
                            scale=2
                        )
                    
                    with gr.Row():
                        modal_upload_btn = gr.Button(
                            "📤 Upload & Analyze",
                            variant="primary",
                            size="lg",
                            elem_classes="modal-upload-btn"
                        )
                    
                    modal_status = gr.Markdown(
                        "*Select an image above, then click 'Upload & Analyze'*",
                        elem_classes="modal-status-text"
                    )

                # FAQ Quick Questions
                with gr.Group():
                    gr.Markdown("### 💡 Quick Questions (Click to Ask)")
                    
                    with gr.Row():
                        faq_label_1 = gr.Button("🔍 " + FAQ_QUESTIONS[0], size="sm", elem_classes="faq-label")
                        faq_label_2 = gr.Button("🎯 " + FAQ_QUESTIONS[1], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_3 = gr.Button("🎨 " + FAQ_QUESTIONS[2], size="sm", elem_classes="faq-label")
                        faq_label_4 = gr.Button("📝 " + FAQ_QUESTIONS[3], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_5 = gr.Button("📄 " + FAQ_QUESTIONS[4], size="sm", elem_classes="faq-label")
                        faq_label_6 = gr.Button("🎬 " + FAQ_QUESTIONS[5], size="sm", elem_classes="faq-label")
                    
                    # Dynamic topic suggestions
                    with gr.Column(visible=True) as topic_section:
                        gr.Markdown("**✨ Suggested Topics (Based on Your Image):**")
                        with gr.Row():
                            topic_label_1 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_2 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                        with gr.Row():
                            topic_label_3 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_4 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")

                # Chat Interface
                with gr.Group():
                    gr.Markdown("### 💬 Conversation")
                    
                    modal_chatbot = gr.Chatbot(
                        label="",
                        show_label=False,
                        height=280,
                        elem_classes="modal-chatbot",
                        show_copy_button=True,
                        bubble_full_width=False
                    )
                    
                    # Question input with upload icon hint
                    modal_question = gr.Textbox(
                        label="Your Question",
                        show_label=True,
                        placeholder="💬 Type your question here and press Enter...",
                        lines=3,
                        elem_classes="modal-question-input",
                        max_lines=5
                    )
                    
                    with gr.Row():
                        modal_send_btn = gr.Button(
                            "📤 Send Question",
                            variant="primary",
                            size="lg",
                            elem_classes="modal-send-btn"
                        )

    # ===== WIRE EVENTS =====

    def open_modal():
        return gr.update(visible=True)
    
    def close_modal():
        return gr.update(visible=False)

    # Open/Close modal
    chat_trigger_btn.click(fn=open_modal, outputs=[chatbot_modal])
    close_modal_btn.click(fn=close_modal, outputs=[chatbot_modal])

    # FAQ clicks
    faq_label_1.click(lambda: FAQ_QUESTIONS[0], outputs=[modal_question])
    faq_label_2.click(lambda: FAQ_QUESTIONS[1], outputs=[modal_question])
    faq_label_3.click(lambda: FAQ_QUESTIONS[2], outputs=[modal_question])
    faq_label_4.click(lambda: FAQ_QUESTIONS[3], outputs=[modal_question])
    faq_label_5.click(lambda: FAQ_QUESTIONS[4], outputs=[modal_question])
    faq_label_6.click(lambda: FAQ_QUESTIONS[5], outputs=[modal_question])

    # Image upload with better status message
    def upload_with_status(image, session_id):
        if image is None:
            return "⚠️ Please select an image first!", gr.update(), gr.update(), gr.update(), gr.update()
        
        status, chip1, chip2, chip3, chip4 = handlers["upload_image"](image, session_id)
        return f"✅ {status}", chip1, chip2, chip3, chip4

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

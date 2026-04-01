"""
Vivekanandha Educational Institutions - Improved Upload UX
Clear upload button, simplified flow with single send button
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.live_components_vivekanandha import (
    create_hero_section, create_leadership_section, create_rankings_section,
    create_institutions_section, create_events_section, create_links_section,
    create_digital_services, create_contact_section, create_footer
)
from ui.live_event_handlers import create_live_event_handlers

# AI Chatbot Suggested Prompts
ADMISSION_PROMPTS = [
    "How to apply for admission?",
    "What courses are available?",
    "What are the fees details?",
    "Tell me about hostel facilities",
    "Scholarship information",
    "Placement records"
]


def create_live_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Vivekanandha website with improved upload UX.
    Single send button handles both image upload and questions.
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())

    with gr.Column(elem_classes="live-mode-container"):

        # ===== WEBSITE CONTENT =====
        create_hero_section()
        create_leadership_section()
        create_rankings_section()
        create_institutions_section()
        create_events_section()
        create_links_section()
        create_digital_services()
        create_contact_section()
        create_footer()

        # ===== FLOATING BUTTON =====
        with gr.Row(elem_classes="floating-chat-trigger", visible=True):
            chat_trigger_btn = gr.Button(
                "",
                elem_id="floating-chat-btn",
                elem_classes="chatbot-float-btn",
                variant="primary"
            )

        # ===== CHATBOT MODAL =====
        chatbot_modal = gr.Column(
            visible=False,
            elem_id="chatbot-modal",
            elem_classes="chatbot-popup"
        )
        
        with chatbot_modal:
            # Header
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("""
                <div style='flex: 1;'>
                    <h3 style='margin: 0; font-size: 1.15rem; font-weight: 600;'>🤖 AI Visual Assistant</h3>
                    <p style='margin: 4px 0 0 0; font-size: 0.85rem; opacity: 0.9;'>
                        Upload image & ask questions
                    </p>
                </div>
                """)
                close_modal_btn = gr.Button("✕", elem_classes="chatbot-popup-close", size="sm")

            # Content
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Welcome
                gr.HTML("""
                <div style='background: rgba(0, 102, 255, 0.08); padding: 14px; border-radius: 10px; 
                            margin-bottom: 16px; border: 1px solid rgba(0, 102, 255, 0.2);'>
                    <p style='margin: 0; color: rgba(255, 255, 255, 0.85); font-size: 0.9rem; line-height: 1.5;'>
                        <strong>Quick Start:</strong><br>
                        1. Click 📎 to upload an image<br>
                        2. Type your question or click a suggestion<br>
                        3. Press Send to get AI answers
                    </p>
                </div>
                """)
                
                # Image Upload - Hidden file input with clear button
                modal_image = gr.Image(
                    type="pil",
                    label="",
                    height=0,
                    show_label=False,
                    visible=False,
                    interactive=True
                )
                
                # Image Preview Area
                with gr.Group():
                    image_preview = gr.Image(
                        type="pil",
                        label="",
                        height=180,
                        show_label=False,
                        elem_classes="modal-image-preview",
                        interactive=False,
                        visible=False
                    )
                    
                    modal_status = gr.Markdown(
                        "",
                        elem_classes="modal-status-text",
                        visible=False
                    )

                # Quick Questions
                with gr.Group():
                    gr.Markdown("### 💡 Quick Questions")
                    
                    with gr.Row():
                        prompt_1 = gr.Button(ADMISSION_PROMPTS[0], size="sm", elem_classes="faq-label")
                        prompt_2 = gr.Button(ADMISSION_PROMPTS[1], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        prompt_3 = gr.Button(ADMISSION_PROMPTS[2], size="sm", elem_classes="faq-label")
                        prompt_4 = gr.Button(ADMISSION_PROMPTS[3], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        prompt_5 = gr.Button(ADMISSION_PROMPTS[4], size="sm", elem_classes="faq-label")
                        prompt_6 = gr.Button(ADMISSION_PROMPTS[5], size="sm", elem_classes="faq-label")
                    
                    # Image topics
                    with gr.Column(visible=False) as topics_section:
                        gr.Markdown("**Image Topics:**")
                        with gr.Row():
                            topic_label_1 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_2 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                        with gr.Row():
                            topic_label_3 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                            topic_label_4 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")

                # Chat - GPT Style
                with gr.Group():
                    gr.Markdown("### 💬 Conversation")
                    
                    modal_chatbot = gr.Chatbot(
                        label="",
                        show_label=False,
                        height=220,
                        elem_classes="modal-chatbot",
                        show_copy_button=True,
                        bubble_full_width=False
                    )
                    
                    # Input row with upload button
                    with gr.Row():
                        upload_btn = gr.Button(
                            "📎",
                            size="lg",
                            elem_classes="upload-icon-btn",
                            scale=0,
                            min_width=48
                        )
                        modal_question = gr.Textbox(
                            label="",
                            show_label=False,
                            placeholder="Type your question here...",
                            lines=2,
                            elem_classes="modal-question-input",
                            max_lines=3,
                            scale=4
                        )
                        modal_send_btn = gr.Button(
                            "➤",
                            variant="primary",
                            size="lg",
                            elem_classes="modal-send-btn-icon",
                            scale=0,
                            min_width=48
                        )

    # ===== EVENTS =====

    # Open/Close
    chat_trigger_btn.click(
        fn=lambda: gr.update(visible=True),
        outputs=[chatbot_modal],
        queue=False
    )
    
    close_modal_btn.click(
        fn=lambda: gr.update(visible=False),
        outputs=[chatbot_modal],
        queue=False
    )

    # Upload button triggers file selector
    upload_btn.click(
        fn=lambda: None,
        outputs=None,
        js="() => { document.querySelector('#chatbot-modal input[type=file]').click(); }"
    )

    # When image is selected, process it
    def process_upload(image, session_id):
        if image is None:
            return (
                gr.update(visible=False),
                gr.update(visible=False),
                gr.update(visible=False),
                gr.update(),
                gr.update(),
                gr.update(),
                gr.update()
            )
        
        # Upload image and get topics
        result = handlers["upload_image"](image, session_id)
        status = result[0]
        chips = result[1:5]
        
        return (
            gr.update(value=image, visible=True),
            gr.update(value=f"✅ {status}", visible=True),
            gr.update(visible=True),
            chips[0],
            chips[1],
            chips[2],
            chips[3]
        )

    modal_image.change(
        fn=process_upload,
        inputs=[modal_image, live_session_id],
        outputs=[image_preview, modal_status, topics_section, topic_label_1, topic_label_2, topic_label_3, topic_label_4]
    )

    # Prompts
    prompt_1.click(lambda: ADMISSION_PROMPTS[0], outputs=[modal_question], queue=False)
    prompt_2.click(lambda: ADMISSION_PROMPTS[1], outputs=[modal_question], queue=False)
    prompt_3.click(lambda: ADMISSION_PROMPTS[2], outputs=[modal_question], queue=False)
    prompt_4.click(lambda: ADMISSION_PROMPTS[3], outputs=[modal_question], queue=False)
    prompt_5.click(lambda: ADMISSION_PROMPTS[4], outputs=[modal_question], queue=False)
    prompt_6.click(lambda: ADMISSION_PROMPTS[5], outputs=[modal_question], queue=False)

    # Topics
    topic_label_1.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_1],
        outputs=[modal_question],
        queue=False
    )
    topic_label_2.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_2],
        outputs=[modal_question],
        queue=False
    )
    topic_label_3.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_3],
        outputs=[modal_question],
        queue=False
    )
    topic_label_4.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_4],
        outputs=[modal_question],
        queue=False
    )

    # Send question
    def send_handler(question, session_id):
        if not question or not question.strip():
            return gr.update(), ""
        
        history, cleared_input = handlers["ask_question"](question, session_id)
        return history, cleared_input

    modal_send_btn.click(
        fn=send_handler,
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )
    
    modal_question.submit(
        fn=send_handler,
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )

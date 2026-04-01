"""
Live/Prod mode interface - Real floating chatbot like live chat widgets.
User clicks floating button → popup opens → upload image → ask questions.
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
    Build Live mode with floating chatbot widget.
    
    Flow:
    1. User sees college website
    2. Floating chat button visible in bottom-right
    3. Click button → chatbot modal opens
    4. User uploads image
    5. FAQ question labels appear
    6. User clicks FAQ or types question
    7. User hits Enter or Send to get answer
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())
    
    # State to track if chatbot is open
    chatbot_open = gr.State(value=False)

    with gr.Column(elem_classes="live-mode-container"):

        # ===== COLLEGE WEBSITE CONTENT (FULL WIDTH) =====
        create_college_hero()
        create_about_section()
        create_programs_section()
        create_contact_section()
        create_college_footer()

        # ===== FLOATING CHAT BUTTON (FIXED POSITION) =====
        # This will be styled with CSS to float in bottom-right corner
        with gr.Row(elem_classes="floating-chat-trigger"):
            chat_trigger_btn = gr.Button(
                "💬",
                elem_id="floating-chat-btn",
                elem_classes="chatbot-float-btn",
                variant="primary"
            )

        # ===== CHATBOT MODAL (HIDDEN BY DEFAULT) =====
        # This opens when user clicks the floating button
        with gr.Column(visible=False, elem_id="chatbot-modal", elem_classes="chatbot-popup") as chatbot_modal:
            
            # Modal Header with Close Button
            with gr.Row(elem_classes="chatbot-popup-header"):
                gr.HTML("""
                <div style='flex: 1;'>
                    <h3 style='margin: 0; font-size: 1.1em;'>🤖 Visual AI Assistant</h3>
                    <p style='margin: 4px 0 0 0; font-size: 0.85em; opacity: 0.9;'>
                        Upload an image and ask questions about it
                    </p>
                </div>
                """)
                close_modal_btn = gr.Button("✕", elem_classes="chatbot-popup-close", size="sm")

            # Modal Content
            with gr.Column(elem_classes="chatbot-popup-content"):
                
                # Step 1: Upload Image
                with gr.Group():
                    gr.Markdown("### 📸 Step 1: Upload Your Image")
                    
                    modal_image = gr.Image(
                        type="pil",
                        label="Uploaded Image",
                        height=280,
                        show_label=True,
                        elem_classes="modal-image-upload",
                        interactive=True
                    )
                    
                    with gr.Row():
                        modal_upload_btn = gr.Button(
                            "📤 Upload Image",
                            variant="primary",
                            size="lg",
                            elem_classes="modal-upload-btn",
                            scale=1
                        )
                    
                    modal_status = gr.Textbox(
                        label="Status",
                        show_label=True,
                        interactive=False,
                        lines=2,
                        placeholder="Select an image above, then click 'Upload Image' button",
                        elem_classes="modal-status"
                    )

                # Step 2: FAQ Question Labels (appear after upload)
                with gr.Group():
                    gr.Markdown("### 💡 Step 2: Choose a Question or Type Your Own")
                    gr.Markdown("*Click any question below to ask:*")
                    
                    with gr.Row():
                        faq_label_1 = gr.Button(FAQ_QUESTIONS[0], size="sm", elem_classes="faq-label")
                        faq_label_2 = gr.Button(FAQ_QUESTIONS[1], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_3 = gr.Button(FAQ_QUESTIONS[2], size="sm", elem_classes="faq-label")
                        faq_label_4 = gr.Button(FAQ_QUESTIONS[3], size="sm", elem_classes="faq-label")
                    with gr.Row():
                        faq_label_5 = gr.Button(FAQ_QUESTIONS[4], size="sm", elem_classes="faq-label")
                        faq_label_6 = gr.Button(FAQ_QUESTIONS[5], size="sm", elem_classes="faq-label")
                    
                    # Topic suggestions (dynamic, appear after upload)
                    gr.Markdown("**Suggested topics based on your image:**")
                    with gr.Row():
                        topic_label_1 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                        topic_label_2 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                    with gr.Row():
                        topic_label_3 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")
                        topic_label_4 = gr.Button("", visible=False, size="sm", elem_classes="topic-label")

                # Step 3: Chat Interface
                with gr.Group():
                    gr.Markdown("### 💬 Step 3: Ask and Get Answers")
                    
                    modal_chatbot = gr.Chatbot(
                        label="Conversation History",
                        show_label=True,
                        height=300,
                        elem_classes="modal-chatbot",
                        show_copy_button=True,
                        bubble_full_width=False
                    )
                    
                    modal_question = gr.Textbox(
                        label="Your Question",
                        show_label=True,
                        placeholder="Type your question here and press Enter...",
                        lines=3,
                        elem_classes="modal-question-input",
                        max_lines=5
                    )
                    
                    with gr.Row():
                        modal_send_btn = gr.Button(
                            "📤 Send Question",
                            variant="primary",
                            size="lg",
                            elem_classes="modal-send-btn",
                            scale=1
                        )

    # ===== WIRE EVENTS =====

    # Open chatbot modal
    def open_modal():
        return gr.update(visible=True)
    
    def close_modal():
        return gr.update(visible=False)

    chat_trigger_btn.click(
        fn=open_modal,
        outputs=[chatbot_modal]
    )

    close_modal_btn.click(
        fn=close_modal,
        outputs=[chatbot_modal]
    )

    # FAQ label clicks - prefill question
    faq_label_1.click(lambda: FAQ_QUESTIONS[0], outputs=[modal_question])
    faq_label_2.click(lambda: FAQ_QUESTIONS[1], outputs=[modal_question])
    faq_label_3.click(lambda: FAQ_QUESTIONS[2], outputs=[modal_question])
    faq_label_4.click(lambda: FAQ_QUESTIONS[3], outputs=[modal_question])
    faq_label_5.click(lambda: FAQ_QUESTIONS[4], outputs=[modal_question])
    faq_label_6.click(lambda: FAQ_QUESTIONS[5], outputs=[modal_question])

    # Image upload
    modal_upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[modal_image, live_session_id],
        outputs=[modal_status, topic_label_1, topic_label_2, topic_label_3, topic_label_4]
    )

    # Topic label clicks
    topic_label_1.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_1],
        outputs=[modal_question]
    )
    topic_label_2.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_2],
        outputs=[modal_question]
    )
    topic_label_3.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_3],
        outputs=[modal_question]
    )
    topic_label_4.click(
        fn=handlers["topic_click"],
        inputs=[topic_label_4],
        outputs=[modal_question]
    )

    # Send question (button)
    modal_send_btn.click(
        fn=handlers["ask_question"],
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )

    # Send question (Enter key)
    modal_question.submit(
        fn=handlers["ask_question"],
        inputs=[modal_question, live_session_id],
        outputs=[modal_chatbot, modal_question]
    )

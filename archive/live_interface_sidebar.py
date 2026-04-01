"""
Live/Prod mode interface - Simplified working version.
College website with integrated chatbot (side-by-side layout).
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
    Build the Live/Prod mode interface - college website with integrated chatbot.
    
    Simple side-by-side layout:
    - Left: College website content (scrollable)
    - Right: Chatbot assistant (fixed)

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
    """

    handlers = create_live_event_handlers(vqa_engine, session_memory)
    live_session_id = gr.State(value=session_memory.create_session())

    with gr.Column(elem_classes="live-mode-container"):
        
        # Main Layout: Two Columns
        with gr.Row():
            
            # ===== LEFT COLUMN: COLLEGE WEBSITE =====
            with gr.Column(scale=3):
                create_college_hero()
                create_about_section()
                create_programs_section()
                create_contact_section()
                create_college_footer()
            
            # ===== RIGHT COLUMN: CHATBOT ASSISTANT =====
            with gr.Column(scale=2, elem_classes="chatbot-sidebar"):
                
                # Header
                gr.HTML("""
                <div style='background: linear-gradient(135deg, #1a237e 0%, #0d47a1 100%); 
                            color: white; padding: 16px; border-radius: 12px 12px 0 0; margin-bottom: 16px;'>
                    <h3 style='margin: 0; font-size: 1.1em;'>🤖 Visual AI Assistant</h3>
                    <p style='margin: 4px 0 0 0; font-size: 0.85em; opacity: 0.9;'>Upload an image and ask questions</p>
                </div>
                """)
                
                # FAQ Section
                with gr.Group():
                    gr.Markdown("### Quick Questions")
                    gr.Markdown("*Click to ask common questions:*")
                    
                    with gr.Row():
                        faq_btn_1 = gr.Button(FAQ_QUESTIONS[0], size="sm", scale=1)
                        faq_btn_2 = gr.Button(FAQ_QUESTIONS[1], size="sm", scale=1)
                    with gr.Row():
                        faq_btn_3 = gr.Button(FAQ_QUESTIONS[2], size="sm", scale=1)
                        faq_btn_4 = gr.Button(FAQ_QUESTIONS[3], size="sm", scale=1)
                    with gr.Row():
                        faq_btn_5 = gr.Button(FAQ_QUESTIONS[4], size="sm", scale=1)
                        faq_btn_6 = gr.Button(FAQ_QUESTIONS[5], size="sm", scale=1)
                
                # Image Upload Section
                with gr.Group():
                    gr.Markdown("### 📸 Upload Image")
                    
                    chatbot_image = gr.Image(
                        type="pil",
                        label="",
                        height=200,
                        show_label=False
                    )
                    
                    upload_btn = gr.Button("Upload Image", variant="primary", size="lg")
                    
                    upload_status = gr.Textbox(
                        label="Status",
                        show_label=False,
                        interactive=False,
                        lines=1,
                        placeholder="No image uploaded yet"
                    )
                    
                    # Topic Suggestions
                    gr.Markdown("**Suggested Topics:**")
                    with gr.Row():
                        topic_chip_1 = gr.Button("", visible=False, size="sm")
                        topic_chip_2 = gr.Button("", visible=False, size="sm")
                    with gr.Row():
                        topic_chip_3 = gr.Button("", visible=False, size="sm")
                        topic_chip_4 = gr.Button("", visible=False, size="sm")
                
                # Chat Section
                with gr.Group():
                    gr.Markdown("### 💬 Conversation")
                    
                    chatbot_history = gr.Chatbot(
                        label="",
                        show_label=False,
                        height=300
                    )
                    
                    question_input = gr.Textbox(
                        label="",
                        show_label=False,
                        placeholder="Type your question here...",
                        lines=2
                    )
                    
                    send_btn = gr.Button("Send Question", variant="primary", size="lg")

    # ===== WIRE EVENTS =====

    # FAQ clicks - prefill question
    faq_btn_1.click(lambda: FAQ_QUESTIONS[0], outputs=[question_input])
    faq_btn_2.click(lambda: FAQ_QUESTIONS[1], outputs=[question_input])
    faq_btn_3.click(lambda: FAQ_QUESTIONS[2], outputs=[question_input])
    faq_btn_4.click(lambda: FAQ_QUESTIONS[3], outputs=[question_input])
    faq_btn_5.click(lambda: FAQ_QUESTIONS[4], outputs=[question_input])
    faq_btn_6.click(lambda: FAQ_QUESTIONS[5], outputs=[question_input])

    # Image upload
    upload_btn.click(
        fn=handlers["upload_image"],
        inputs=[chatbot_image, live_session_id],
        outputs=[upload_status, topic_chip_1, topic_chip_2, topic_chip_3, topic_chip_4]
    )

    # Topic chip clicks
    topic_chip_1.click(
        fn=handlers["topic_click"],
        inputs=[topic_chip_1],
        outputs=[question_input]
    )
    topic_chip_2.click(
        fn=handlers["topic_click"],
        inputs=[topic_chip_2],
        outputs=[question_input]
    )
    topic_chip_3.click(
        fn=handlers["topic_click"],
        inputs=[topic_chip_3],
        outputs=[question_input]
    )
    topic_chip_4.click(
        fn=handlers["topic_click"],
        inputs=[topic_chip_4],
        outputs=[question_input]
    )

    # Send question (button)
    send_btn.click(
        fn=handlers["ask_question"],
        inputs=[question_input, live_session_id],
        outputs=[chatbot_history, question_input]
    )

    # Send question (Enter key)
    question_input.submit(
        fn=handlers["ask_question"],
        inputs=[question_input, live_session_id],
        outputs=[chatbot_history, question_input]
    )

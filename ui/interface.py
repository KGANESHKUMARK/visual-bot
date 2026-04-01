import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.components import (
    create_header, create_mode_selector, create_basic_instructions,
    create_footer, create_advanced_capabilities
)
from ui.styles import CUSTOM_CSS
from ui.event_handlers import create_event_handlers
from config.constants import QUESTION_TYPES


def create_gradio_interface(vqa_engine: VisualQAEngine, session_memory: SessionMemory) -> gr.Blocks:
    """
    Create the Gradio UI for the Visual Conversational Intelligence Engine.
    
    UI Components:
    - Mode selector (Basic / Advanced)
    - Image upload with guided topic suggestions
    - Question input with type selector (Advanced Mode)
    - Chat history display
    - Advanced controls and metadata (Advanced Mode only)
    
    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
        
    Returns:
        Gradio Blocks interface
    """
    
    handlers = create_event_handlers(vqa_engine, session_memory)
    
    with gr.Blocks(title="Visual Conversational Intelligence Engine") as demo:
        session_id = gr.State(value=session_memory.create_session())
        
        mode_state = gr.State(value="Basic")
        
        create_header()
        
        with gr.Row():
            mode_selector = create_mode_selector()
        
        basic_instructions = create_basic_instructions()
        
        with gr.Row():
            with gr.Column(scale=1):
                with gr.Group():
                    gr.Markdown("### Upload Image")
                    image_input = gr.Image(
                        type="pil",
                        label="Drag and drop or click to upload",
                        height=400
                    )
                    upload_status = gr.Textbox(
                        label="Status",
                        interactive=False,
                        lines=1
                    )
                    upload_btn = gr.Button("Upload Image", variant="primary", size="lg")
                    
                    gr.Markdown("#### Suggested Visual Topics (Guidance Only)")
                    gr.Markdown("*Click a topic to prefill your question. These are suggestions, not exhaustive object lists.*")
                    
                    with gr.Row():
                        topic_btn_1 = gr.Button("", visible=False, size="sm")
                        topic_btn_2 = gr.Button("", visible=False, size="sm")
                        topic_btn_3 = gr.Button("", visible=False, size="sm")
                        topic_btn_4 = gr.Button("", visible=False, size="sm")
            
            with gr.Column(scale=1):
                with gr.Group():
                    gr.Markdown("### Ask Questions")
                    chatbot = gr.Chatbot(
                        label="Conversation History",
                        height=400,
                        autoscroll=False
                    )
                    question_input = gr.Textbox(
                        label="Your Question",
                        placeholder="Ask a question about the uploaded image...",
                        lines=2
                    )
                    
                    with gr.Row():
                        submit_btn = gr.Button("Ask Question", variant="primary", size="lg")
                        reset_btn_basic = gr.Button("Reset All", variant="secondary", size="lg")
        
        with gr.Group(visible=False) as advanced_panel:
            gr.Markdown("## Advanced Controls & Metadata")
            
            with gr.Row():
                with gr.Column(scale=1):
                    gr.Markdown("### Question Type Selector (Guidance)")
                    question_type = gr.Dropdown(
                        choices=QUESTION_TYPES,
                        label="Select Question Type",
                        info="This is for guidance only. It does not change AI logic.",
                        value=QUESTION_TYPES[0]
                    )
                
                with gr.Column(scale=1):
                    gr.Markdown("### Session Metadata")
                    session_metadata = gr.Markdown(
                        "**Session ID:** Not initialized\n**Image Loaded:** No\n**Conversation Turns:** 0"
                    )
                    refresh_metadata_btn = gr.Button("Refresh Metadata", size="sm")
            
            with gr.Row():
                create_advanced_capabilities()
            
            with gr.Row():
                gr.Markdown("### Reset Controls")
            with gr.Row():
                clear_chat_btn = gr.Button("Clear Chat Only", variant="secondary")
                remove_image_btn = gr.Button("Remove Image Only", variant="secondary")
                full_reset_btn = gr.Button("Full Reset (Image + Chat)", variant="stop")
        
        create_footer()
        
        mode_selector.change(
            fn=handlers["toggle_mode"],
            inputs=[mode_selector],
            outputs=[advanced_panel, basic_instructions, reset_btn_basic]
        )
        
        upload_btn.click(
            fn=handlers["upload_image"],
            inputs=[image_input, session_id],
            outputs=[upload_status, topic_btn_1, topic_btn_2, topic_btn_3, topic_btn_4]
        )
        
        topic_btn_1.click(
            fn=handlers["topic_click"],
            inputs=[topic_btn_1],
            outputs=[question_input]
        )
        topic_btn_2.click(
            fn=handlers["topic_click"],
            inputs=[topic_btn_2],
            outputs=[question_input]
        )
        topic_btn_3.click(
            fn=handlers["topic_click"],
            inputs=[topic_btn_3],
            outputs=[question_input]
        )
        topic_btn_4.click(
            fn=handlers["topic_click"],
            inputs=[topic_btn_4],
            outputs=[question_input]
        )
        
        submit_btn.click(
            fn=handlers["ask_question"],
            inputs=[question_input, session_id],
            outputs=[chatbot, question_input]
        )
        
        question_input.submit(
            fn=handlers["ask_question"],
            inputs=[question_input, session_id],
            outputs=[chatbot, question_input]
        )
        
        question_type.change(
            fn=handlers["question_type_change"],
            inputs=[question_type],
            outputs=[question_input]
        )
        
        refresh_metadata_btn.click(
            fn=handlers["refresh_metadata"],
            inputs=[session_id],
            outputs=[session_metadata]
        )
        
        clear_chat_btn.click(
            fn=handlers["clear_chat"],
            inputs=[session_id],
            outputs=[upload_status, chatbot]
        )
        
        remove_image_btn.click(
            fn=handlers["remove_image"],
            inputs=[session_id],
            outputs=[upload_status, image_input]
        )
        
        full_reset_btn.click(
            fn=handlers["full_reset"],
            inputs=[session_id],
            outputs=[upload_status, chatbot, image_input, topic_btn_1, topic_btn_2, topic_btn_3, topic_btn_4]
        )
        
        reset_btn_basic.click(
            fn=handlers["basic_reset"],
            inputs=[session_id],
            outputs=[upload_status, chatbot, image_input]
        )
    
    return demo

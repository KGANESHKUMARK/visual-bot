import gradio as gr
from config.settings import AppConfig
from config.constants import UI_MODES


def create_header():
    """Create the application header."""
    return gr.Markdown(f"""
    # {AppConfig.APP_TITLE}
    
    **{AppConfig.APP_DESCRIPTION}**
    """)


def create_mode_selector():
    """Create the mode selector component."""
    return gr.Radio(
        choices=[UI_MODES["BASIC"], UI_MODES["ADVANCED"]],
        value=UI_MODES["BASIC"],
        label="Interface Mode",
        info="Basic Mode: Student-friendly interface | Advanced Mode: Research/admin view with additional controls",
        elem_classes="mode-selector"
    )


def create_basic_instructions():
    """Create basic mode instructions."""
    return gr.Markdown("""
    ### How to use (Student View):
    1. **Upload an image**
    2. **Ask questions** about the image
    3. **Continue the conversation** - ask follow-up questions without re-uploading
    4. **Reset** to start over with a new image
    
    **Note:** All answers are strictly grounded in the uploaded image.
    """, visible=True)


def create_footer():
    """Create the application footer."""
    return gr.Markdown("""
    ---
    **Academic Prototype** | Demonstrates AI system design for visual question answering
    
    **Tech Stack:** Python • HuggingFace BLIP • Gradio • Session-based Memory
    """)


def create_advanced_capabilities():
    """Create the capabilities and limitations info box."""
    return gr.Markdown("""
    ### System Capabilities & Limitations
    
    **What this system CAN do:**
    - Image-grounded Question Answering
    - Single-image Conversational Memory
    - Multi-turn dialogue about the same image
    
    **What this system CANNOT do:**
    - Exhaustive Object Listing (not object detection)
    - Multi-image Reasoning
    - Precise Counting (VQA models have known limitations)
    - Open-domain knowledge questions unrelated to the image
    
    *This is an academic prototype demonstrating AI system design, not a production object detection system.*
    """)

import gradio as gr
from typing import List
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from services.question_handler import (
    process_question, handle_image_upload, reset_conversation,
    clear_chat_only, remove_image_only, get_session_metadata
)
from utils.formatters import format_history_for_chatbot
from utils.topic_generator import generate_visual_topic_suggestions
from config.constants import QUESTION_TYPE_EXAMPLES, UI_MODES


def create_event_handlers(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Factory function to create all event handlers with closures over engine and memory.
    
    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
        
    Returns:
        Dictionary of event handler functions
    """
    
    def toggle_mode(mode_choice):
        """Toggle between Basic and Advanced Mode."""
        is_advanced = (mode_choice == UI_MODES["ADVANCED"])
        # Return outputs as a tuple/list in the order: advanced_panel, basic_instructions, reset_btn_basic
        return (
            gr.update(visible=is_advanced),
            gr.update(visible=not is_advanced),
            gr.update(visible=not is_advanced),
        )
    
    def upload_image_handler(image, session_id):
        """Handle image upload event."""
        status = handle_image_upload(session_memory, session_id, image)
        
        suggestions = generate_visual_topic_suggestions(vqa_engine, image)
        
        updates = []
        for i in range(4):
            if i < len(suggestions):
                updates.append(gr.update(value=suggestions[i], visible=True))
            else:
                updates.append(gr.update(value="", visible=False))
        
        return [status] + updates
    
    def topic_click_handler(topic_text):
        """Handle topic chip click."""
        return f"What is the {topic_text} in the image?"
    
    def ask_question_handler(question, session_id):
        """Handle question submission."""
        answer, history = process_question(
            vqa_engine, session_memory, session_id, question
        )
        formatted_history = format_history_for_chatbot(history)
        return formatted_history, ""
    
    def question_type_change_handler(question_type):
        """Handle question type selector change."""
        return QUESTION_TYPE_EXAMPLES.get(question_type, "")
    
    def refresh_metadata_handler(session_id):
        """Refresh session metadata display."""
        return get_session_metadata(session_memory, session_id)
    
    def clear_chat_handler(session_id):
        """Clear chat only (Advanced Mode)."""
        status, history = clear_chat_only(session_memory, session_id)
        return status, []
    
    def remove_image_handler(session_id):
        """Remove image only (Advanced Mode)."""
        status, image = remove_image_only(session_memory, session_id)
        return status, image
    
    def full_reset_handler(session_id):
        """Full reset (Advanced Mode)."""
        status, history, image = reset_conversation(session_memory, session_id)
        return status, [], image, "", "", "", ""
    
    def basic_reset_handler(session_id):
        """Basic mode reset."""
        status, history, image = reset_conversation(session_memory, session_id)
        return status, [], image
    
    return {
        "toggle_mode": toggle_mode,
        "upload_image": upload_image_handler,
        "topic_click": topic_click_handler,
        "ask_question": ask_question_handler,
        "question_type_change": question_type_change_handler,
        "refresh_metadata": refresh_metadata_handler,
        "clear_chat": clear_chat_handler,
        "remove_image": remove_image_handler,
        "full_reset": full_reset_handler,
        "basic_reset": basic_reset_handler
    }

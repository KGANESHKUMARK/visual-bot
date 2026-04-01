"""
Event handlers for Live/Prod mode with floating chatbot.
Reuses core engine and session memory -- only the UI interaction layer is different.
"""

import gradio as gr
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from services.question_handler import (
    process_question, handle_image_upload, reset_conversation
)
from utils.formatters import format_history_for_chatbot
from utils.topic_generator import generate_visual_topic_suggestions


# Predefined FAQ questions
FAQ_QUESTIONS = [
    "What objects are in the image?",
    "What is the main subject?",
    "What colors are visible?",
    "Describe the scene",
    "Is there any text?",
    "What is happening?",
]


def create_live_event_handlers(vqa_engine: VisualQAEngine, session_memory: SessionMemory):
    """
    Factory function to create Live mode event handlers with floating chatbot.

    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage

    Returns:
        Dictionary of event handler functions for Live mode
    """

    def open_chatbot():
        """Open the chatbot popup."""
        return gr.update(visible=True)

    def close_chatbot():
        """Close the chatbot popup."""
        return gr.update(visible=False)

    def live_upload_image(image, session_id):
        """Handle image upload in floating chatbot."""
        status = handle_image_upload(session_memory, session_id, image)
        suggestions = generate_visual_topic_suggestions(vqa_engine, image)

        chip_updates = []
        for i in range(4):
            if i < len(suggestions):
                chip_updates.append(gr.update(value=suggestions[i], visible=True))
            else:
                chip_updates.append(gr.update(value="", visible=False))

        return (status,) + tuple(chip_updates)

    def live_ask_question(question, session_id):
        """Handle question submission in floating chatbot."""
        answer, history = process_question(
            vqa_engine, session_memory, session_id, question
        )
        formatted_history = format_history_for_chatbot(history)
        return formatted_history, ""

    def live_topic_click(topic_text):
        """Handle topic chip click in floating chatbot."""
        return f"What is the {topic_text} in the image?"

    def live_reset(session_id):
        """Reset everything in floating chatbot."""
        status, history, image = reset_conversation(session_memory, session_id)
        return (
            status,
            [],
            None,
            gr.update(value="", visible=False),
            gr.update(value="", visible=False),
            gr.update(value="", visible=False),
            gr.update(value="", visible=False),
        )

    return {
        "open_chatbot": open_chatbot,
        "close_chatbot": close_chatbot,
        "upload_image": live_upload_image,
        "ask_question": live_ask_question,
        "topic_click": live_topic_click,
        "reset": live_reset,
    }

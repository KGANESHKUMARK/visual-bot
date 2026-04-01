from typing import List, Tuple, Dict


def format_history_for_chatbot(history: List[Tuple[str, str]]) -> List[Dict[str, str]]:
    """
    Convert internal (question, answer) tuples into
    Gradio 6.x Chatbot messages format.
    
    Args:
        history: List of (question, answer) tuples
        
    Returns:
        List of message dicts with 'role' and 'content' keys
    """
    messages = []
    for q, a in history:
        messages.append({"role": "user", "content": q})
        messages.append({"role": "assistant", "content": a})
    return messages


def format_session_metadata(session_id: str, image_loaded: bool, turn_count: int) -> str:
    """
    Format session metadata for display.
    
    Args:
        session_id: Session identifier
        image_loaded: Whether image is loaded
        turn_count: Number of conversation turns
        
    Returns:
        Formatted metadata string
    """
    image_status = "Yes" if image_loaded else "No"
    
    return f"""**Session ID:** `{session_id[:8]}...`
**Image Loaded:** {image_status}
**Conversation Turns:** {turn_count}"""

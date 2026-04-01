from typing import Tuple, List
from PIL import Image
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from utils.validators import validate_question
from config.constants import ERROR_MESSAGES, SUCCESS_MESSAGES


def process_question(
    vqa_engine: VisualQAEngine,
    session_memory: SessionMemory,
    session_id: str,
    question: str
) -> Tuple[str, List[Tuple[str, str]]]:
    """
    Process a user question and generate an image-grounded answer.
    
    This function orchestrates the core conversational flow:
    1. Validate inputs
    2. Retrieve image from session
    3. Generate answer using vision-language model
    4. Update conversation history
    5. Return answer + updated history
    
    Args:
        vqa_engine: Visual QA inference engine
        session_memory: Session storage
        session_id: Current session identifier
        question: User's question
        
    Returns:
        (answer, updated_conversation_history)
    """
    image = session_memory.get_image(session_id)
    
    is_valid, error_msg = validate_question(question, image)
    if not is_valid:
        return error_msg, session_memory.get_history(session_id)
    
    answer = vqa_engine.answer_question(image, question)
    
    session_memory.add_to_history(session_id, question, answer)
    
    return answer, session_memory.get_history(session_id)


def handle_image_upload(
    session_memory: SessionMemory,
    session_id: str,
    image: Image.Image
) -> str:
    """
    Handle image upload and store in session memory.
    
    Args:
        session_memory: Session storage
        session_id: Current session identifier
        image: Uploaded PIL Image
        
    Returns:
        Confirmation message
    """
    if image is None:
        return ERROR_MESSAGES["NO_IMAGE_UPLOADED"]
    
    session_memory.store_image(session_id, image)
    
    return SUCCESS_MESSAGES["IMAGE_UPLOADED"]


def reset_conversation(
    session_memory: SessionMemory,
    session_id: str
) -> Tuple[str, List, None]:
    """
    Reset the conversation (clear image and history).
    
    Args:
        session_memory: Session storage
        session_id: Current session identifier
        
    Returns:
        (status_message, empty_history, None_for_image)
    """
    session_memory.reset_session(session_id)
    return SUCCESS_MESSAGES["CONVERSATION_RESET"], [], None


def clear_chat_only(
    session_memory: SessionMemory,
    session_id: str
) -> Tuple[str, List]:
    """
    Clear conversation history only (keep image).
    
    Args:
        session_memory: Session storage
        session_id: Current session identifier
        
    Returns:
        (status_message, empty_history)
    """
    session_memory.clear_history(session_id)
    return SUCCESS_MESSAGES["CHAT_CLEARED"], []


def remove_image_only(
    session_memory: SessionMemory,
    session_id: str
) -> Tuple[str, None]:
    """
    Remove image only (keep conversation history).
    
    Args:
        session_memory: Session storage
        session_id: Current session identifier
        
    Returns:
        (status_message, None_for_image)
    """
    session_memory.remove_image(session_id)
    return SUCCESS_MESSAGES["IMAGE_REMOVED"], None


def get_session_metadata(
    session_memory: SessionMemory,
    session_id: str
) -> str:
    """
    Get session metadata for Advanced Mode display.
    
    Args:
        session_memory: Session storage
        session_id: Current session identifier
        
    Returns:
        Formatted metadata string
    """
    from utils.formatters import format_session_metadata
    
    info = session_memory.get_session_info(session_id)
    
    if not info['exists']:
        return "Session ID: Unknown\nImage Loaded: No\nConversation Turns: 0"
    
    return format_session_metadata(session_id, info['image_loaded'], info['turn_count'])

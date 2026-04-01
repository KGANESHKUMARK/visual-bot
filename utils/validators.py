from typing import Optional, Tuple
from PIL import Image
from config.constants import ERROR_MESSAGES


def validate_question(question: str, image: Optional[Image.Image]) -> Tuple[bool, str]:
    """
    Validate that conditions are met for answering a question.
    
    Validation rules:
    1. Image must be uploaded
    2. Question must not be empty
    
    Args:
        question: User's input question
        image: Stored image (or None)
        
    Returns:
        (is_valid, error_message)
    """
    if image is None:
        return False, ERROR_MESSAGES["NO_IMAGE"]
    
    if not question or question.strip() == "":
        return False, ERROR_MESSAGES["EMPTY_QUESTION"]
    
    return True, ""

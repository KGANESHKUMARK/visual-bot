import re
from typing import List
from PIL import Image
from config.constants import INTERNAL_PROMPTS, STOP_WORDS, MIN_WORD_LENGTH
from config.settings import AppConfig


def generate_visual_topic_suggestions(vqa_engine, image: Image.Image) -> List[str]:
    """
    Generate guided visual topic suggestions using the SAME BLIP VQA model.
    
    IMPORTANT:
    - This is GUIDANCE ONLY, not object detection
    - Uses a small, fixed set of internal prompts
    - Extracts 1-4 single-word nouns only
    - Does NOT claim to list all objects
    
    Args:
        vqa_engine: Visual QA inference engine
        image: Uploaded PIL Image
        
    Returns:
        List of 1-4 single-word topic suggestions
    """
    if image is None:
        return []
    
    suggestions = []
    
    for prompt in INTERNAL_PROMPTS:
        try:
            answer = vqa_engine.answer_question(image, prompt)
            words = re.findall(r'\b[a-zA-Z]+\b', answer.lower())
            meaningful_words = [
                w for w in words 
                if w not in STOP_WORDS and len(w) > MIN_WORD_LENGTH
            ]
            if meaningful_words:
                suggestions.append(meaningful_words[0])
        except:
            continue
    
    unique_suggestions = list(dict.fromkeys(suggestions))[:AppConfig.MAX_TOPIC_SUGGESTIONS]
    return unique_suggestions

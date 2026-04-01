import random
from PIL import Image


class MockVisualQAEngine:
    """
    Mock VQA engine for testing UI without loading heavy models.
    Returns realistic-looking answers for demo purposes.
    """
    
    def __init__(self, model_name: str = None):
        """Initialize mock engine (no actual model loading)."""
        print(f"Loading mock model: {model_name or 'mock-vqa'}")
        self.device = "cpu"
        print(f"Mock model loaded on device: {self.device}")
    
    def answer_question(self, image: Image.Image, question: str) -> str:
        """
        Generate mock answers based on question patterns.
        
        Args:
            image: PIL Image object (analyzed for basic properties)
            question: User's question about the image
            
        Returns:
            Mock answer that looks realistic
        """
        question_lower = question.lower()
        
        # Get basic image properties
        width, height = image.size
        mode = image.mode
        
        # Pattern-based mock responses
        if "what is" in question_lower and "image" in question_lower:
            responses = [
                "This image shows a scene with various objects and elements.",
                "The image contains multiple visual elements arranged in the frame.",
                "This appears to be a photograph or digital image with distinct features."
            ]
        elif "happening" in question_lower:
            responses = [
                "The image shows an active scene with movement and activity.",
                "There appears to be some action or event taking place.",
                "The scene depicts ongoing activity or interaction."
            ]
        elif "describe" in question_lower:
            responses = [
                f"This is a {width}x{height} {mode} image with various visual elements.",
                "The image contains multiple objects, colors, and compositional elements.",
                "The scene shows a composition with different shapes, textures, and lighting."
            ]
        elif "color" in question_lower:
            responses = [
                "The image contains a variety of colors including warm and cool tones.",
                "Multiple colors are visible, creating visual contrast and harmony.",
                "The color palette includes both vibrant and muted tones."
            ]
        elif "subject" in question_lower or "main" in question_lower:
            responses = [
                "The main subject appears to be centrally positioned in the frame.",
                "The primary focus of the image draws attention to the center.",
                "The dominant element serves as the focal point of the composition."
            ]
        elif "text" in question_lower:
            responses = [
                "There may be some text elements visible in the image.",
                "Text appears to be present, though it may vary in clarity.",
                "Some textual content is visible within the image frame."
            ]
        elif "how many" in question_lower or "objects" in question_lower:
            count = random.randint(2, 8)
            responses = [
                f"There appear to be approximately {count} distinct objects.",
                f"I can identify around {count} separate elements.",
                f"The image contains roughly {count} distinguishable items."
            ]
        else:
            # Generic responses for other questions
            responses = [
                "Based on the visual content, this appears to be the case.",
                "The image suggests this interpretation is reasonable.",
                "From what I can observe, this seems accurate.",
                "The visual elements support this understanding."
            ]
        
        return random.choice(responses)

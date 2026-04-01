import torch
from PIL import Image
from transformers import BlipProcessor, BlipForQuestionAnswering
from config.settings import AppConfig


class VisualQAEngine:
    """
    Core inference engine using BLIP (Bootstrapping Language-Image Pre-training).
    
    BLIP is a vision-language model that can answer questions about images.
    We use the pretrained model without any fine-tuning.
    """
    
    def __init__(self, model_name: str = None):
        """
        Initialize the BLIP model and processor.
        
        Args:
            model_name: HuggingFace model identifier (uses config default if None)
        """
        if model_name is None:
            model_name = AppConfig.MODEL_NAME
        
        print(f"Loading model: {model_name}")
        self.processor = BlipProcessor.from_pretrained(model_name)
        self.model = BlipForQuestionAnswering.from_pretrained(model_name)
        
        self.device = AppConfig.get_device()
        self.model.to(self.device)
        print(f"Model loaded on device: {self.device}")
    
    def answer_question(self, image: Image.Image, question: str) -> str:
        """
        Generate an answer to a question about the image.
        
        This is a PURE FUNCTION suitable for REST APIs:
        - Takes image + question as input
        - Returns answer as output
        - No side effects
        
        Args:
            image: PIL Image object
            question: User's question about the image
            
        Returns:
            Generated answer grounded in the image
        """
        inputs = self.processor(image, question, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            outputs = self.model.generate(**inputs, max_length=AppConfig.MAX_ANSWER_LENGTH)
        
        answer = self.processor.decode(outputs[0], skip_special_tokens=True)
        
        return answer

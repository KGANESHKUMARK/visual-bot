import os
from typing import Optional


class AppConfig:
    """
    Centralized configuration management for the Visual Conversational Intelligence Engine.
    
    Environment variables can override default values for deployment flexibility.
    """
    
    # Model options (same API, drop-in replacement):
    #   "Salesforce/blip-vqa-base"           - Fast, lighter, shorter answers
    #   "Salesforce/blip-vqa-capfilt-large"  - Better accuracy, longer answers (recommended)
    MODEL_NAME: str = os.getenv("VQA_MODEL_NAME", "Salesforce/blip-vqa-base")
    
    DEVICE: str = os.getenv("VQA_DEVICE", "cpu")
    
    DEFAULT_APP_MODE: str = os.getenv("DEFAULT_APP_MODE", "live")
    
    MAX_ANSWER_LENGTH: int = int(os.getenv("VQA_MAX_ANSWER_LENGTH", "50"))
    
    SERVER_NAME: str = os.getenv("GRADIO_SERVER_NAME", "0.0.0.0")
    SERVER_PORT: int = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    SHARE_LINK: bool = os.getenv("GRADIO_SHARE", "false").lower() == "true"
    
    ENABLE_QUEUE: bool = os.getenv("GRADIO_ENABLE_QUEUE", "true").lower() == "true"
    MAX_CONCURRENT_USERS: int = int(os.getenv("MAX_CONCURRENT_USERS", "10"))
    
    MAX_TOPIC_SUGGESTIONS: int = int(os.getenv("MAX_TOPIC_SUGGESTIONS", "4"))
    
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    APP_TITLE: str = os.getenv("APP_TITLE", "Visual Conversational Intelligence Engine")
    APP_DESCRIPTION: str = os.getenv(
        "APP_DESCRIPTION",
        "An image-grounded multi-turn conversational system for academic demonstration"
    )
    
    @classmethod
    def get_device(cls) -> str:
        """
        Determine the device to use for model inference.
        
        Returns:
            'cuda' if GPU available and DEVICE is 'auto', otherwise 'cpu'
        """
        if cls.DEVICE == "auto":
            import torch
            return "cuda" if torch.cuda.is_available() else "cpu"
        return cls.DEVICE
    
    @classmethod
    def validate(cls) -> None:
        """
        Validate configuration values.
        Raises ValueError if any configuration is invalid.
        """
        if cls.MAX_ANSWER_LENGTH < 1:
            raise ValueError("MAX_ANSWER_LENGTH must be positive")
        
        if cls.SERVER_PORT < 1 or cls.SERVER_PORT > 65535:
            raise ValueError("SERVER_PORT must be between 1 and 65535")
        
        if cls.MAX_CONCURRENT_USERS < 1:
            raise ValueError("MAX_CONCURRENT_USERS must be positive")
    
    @classmethod
    def display(cls) -> str:
        """
        Display current configuration for debugging.
        
        Returns:
            Formatted configuration string
        """
        return f"""
=== Application Configuration ===
Model: {cls.MODEL_NAME}
Device: {cls.get_device()}
Max Answer Length: {cls.MAX_ANSWER_LENGTH}
Server: {cls.SERVER_NAME}:{cls.SERVER_PORT}
Share Link: {cls.SHARE_LINK}
Max Concurrent Users: {cls.MAX_CONCURRENT_USERS}
Log Level: {cls.LOG_LEVEL}
================================
"""

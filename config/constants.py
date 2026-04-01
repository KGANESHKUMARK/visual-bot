"""
Application-wide constants and enums.
"""

INTERNAL_PROMPTS = [
    "What is the main object in the image?",
    "Is there a furniture item?",
    "Is there an electronic device?",
    "Is there a plant?"
]

STOP_WORDS = {'yes', 'no', 'the', 'a', 'an', 'is', 'are', 'there', 'not'}

MIN_WORD_LENGTH = 2

QUESTION_TYPE_EXAMPLES = {
    "Object Presence": "Is there a [object] in the image?",
    "Object Attribute (Color / Shape)": "What color is the [object]?",
    "Scene Understanding": "What is happening in the image?",
    "Yes / No Verification": "Is the [object] [attribute]?"
}

QUESTION_TYPES = [
    "Object Presence",
    "Object Attribute (Color / Shape)",
    "Scene Understanding",
    "Yes / No Verification"
]

ERROR_MESSAGES = {
    "NO_IMAGE": "Please upload an image first before asking questions.",
    "EMPTY_QUESTION": "Please enter a question.",
    "NO_IMAGE_UPLOADED": "No image uploaded."
}

SUCCESS_MESSAGES = {
    "IMAGE_UPLOADED": "Image uploaded successfully! You can now ask questions about this image.",
    "CONVERSATION_RESET": "Conversation reset. Please upload a new image.",
    "CHAT_CLEARED": "Chat cleared. Image retained.",
    "IMAGE_REMOVED": "Image removed. Chat history retained."
}

UI_MODES = {
    "BASIC": "Basic Mode",
    "ADVANCED": "Advanced Mode"
}

APP_MODES = {
    "LIVE": "Live Mode",
    "RESEARCH": "Research Mode"
}

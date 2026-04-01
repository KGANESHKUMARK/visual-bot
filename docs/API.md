# API Documentation

## Core Components API

### SessionMemory

Manages session state for image-grounded conversations.

#### Methods

##### `create_session() -> str`
Create a new session and return its ID.

**Returns**: Session ID (UUID string)

**Example**:
```python
session_memory = SessionMemory()
session_id = session_memory.create_session()
```

##### `store_image(session_id: str, image: Image.Image) -> None`
Store an image in session memory.

**Parameters**:
- `session_id`: Session identifier
- `image`: PIL Image object

**Example**:
```python
from PIL import Image
img = Image.open("photo.jpg")
session_memory.store_image(session_id, img)
```

##### `get_image(session_id: str) -> Optional[Image.Image]`
Retrieve the stored image from session.

**Parameters**:
- `session_id`: Session identifier

**Returns**: PIL Image or None if not found

##### `add_to_history(session_id: str, question: str, answer: str) -> None`
Add a Q&A pair to conversation history.

**Parameters**:
- `session_id`: Session identifier
- `question`: User's question
- `answer`: System's answer

##### `get_history(session_id: str) -> List[Tuple[str, str]]`
Retrieve conversation history.

**Parameters**:
- `session_id`: Session identifier

**Returns**: List of (question, answer) tuples

##### `reset_session(session_id: str) -> None`
Clear all session data (image + conversation history).

##### `clear_history(session_id: str) -> None`
Clear conversation history only (keep image).

##### `remove_image(session_id: str) -> None`
Remove image only (keep conversation history).

##### `get_session_info(session_id: str) -> Dict[str, Any]`
Get session information.

**Returns**:
```python
{
    'exists': bool,
    'image_loaded': bool,
    'turn_count': int
}
```

---

### VisualQAEngine

Core inference engine using BLIP model.

#### Constructor

```python
VisualQAEngine(model_name: str = None)
```

**Parameters**:
- `model_name`: HuggingFace model identifier (uses config default if None)

**Example**:
```python
engine = VisualQAEngine()  # Uses default from config
# or
engine = VisualQAEngine("Salesforce/blip-vqa-base")
```

#### Methods

##### `answer_question(image: Image.Image, question: str) -> str`
Generate an answer to a question about the image.

**Parameters**:
- `image`: PIL Image object
- `question`: User's question about the image

**Returns**: Generated answer string

**Example**:
```python
from PIL import Image
img = Image.open("photo.jpg")
answer = engine.answer_question(img, "What color is the car?")
print(answer)  # "red"
```

---

### Configuration (AppConfig)

Centralized configuration management.

#### Class Attributes

```python
MODEL_NAME: str              # VQA model identifier
DEVICE: str                  # Device selection ('auto', 'cpu', 'cuda')
MAX_ANSWER_LENGTH: int       # Maximum answer length in tokens
SERVER_NAME: str             # Gradio server name
SERVER_PORT: int             # Gradio server port
SHARE_LINK: bool            # Enable public sharing
ENABLE_QUEUE: bool          # Enable request queuing
MAX_CONCURRENT_USERS: int   # Maximum concurrent users
MAX_TOPIC_SUGGESTIONS: int  # Number of topic suggestions
LOG_LEVEL: str              # Logging level
APP_TITLE: str              # Application title
APP_DESCRIPTION: str        # Application description
```

#### Class Methods

##### `get_device() -> str`
Determine the device to use for model inference.

**Returns**: 'cuda' if GPU available and DEVICE is 'auto', otherwise 'cpu'

##### `validate() -> None`
Validate configuration values. Raises ValueError if invalid.

##### `display() -> str`
Display current configuration for debugging.

**Returns**: Formatted configuration string

---

## Service Layer API

### Question Handler

Business logic for question processing.

#### Functions

##### `process_question(vqa_engine, session_memory, session_id, question) -> Tuple[str, List]`
Process a user question and generate an answer.

**Parameters**:
- `vqa_engine`: VisualQAEngine instance
- `session_memory`: SessionMemory instance
- `session_id`: Session identifier
- `question`: User's question

**Returns**: (answer, updated_conversation_history)

**Example**:
```python
answer, history = process_question(
    vqa_engine, session_memory, session_id, "What is in the image?"
)
```

##### `handle_image_upload(session_memory, session_id, image) -> str`
Handle image upload and store in session.

**Returns**: Status message

##### `reset_conversation(session_memory, session_id) -> Tuple[str, List, None]`
Reset the conversation (clear image and history).

**Returns**: (status_message, empty_history, None)

##### `clear_chat_only(session_memory, session_id) -> Tuple[str, List]`
Clear conversation history only (keep image).

**Returns**: (status_message, empty_history)

##### `remove_image_only(session_memory, session_id) -> Tuple[str, None]`
Remove image only (keep conversation history).

**Returns**: (status_message, None)

##### `get_session_metadata(session_memory, session_id) -> str`
Get session metadata for display.

**Returns**: Formatted metadata string

---

## Utility Functions API

### Validators

##### `validate_question(question: str, image: Optional[Image.Image]) -> Tuple[bool, str]`
Validate that conditions are met for answering a question.

**Parameters**:
- `question`: User's input question
- `image`: Stored image (or None)

**Returns**: (is_valid, error_message)

**Example**:
```python
is_valid, error = validate_question("What is this?", image)
if not is_valid:
    print(error)
```

---

### Formatters

##### `format_history_for_chatbot(history: List[Tuple[str, str]]) -> List[dict]`
Convert internal history to Gradio Chatbot format.

**Parameters**:
- `history`: List of (question, answer) tuples

**Returns**: List of message dictionaries

**Example**:
```python
history = [("Q1", "A1"), ("Q2", "A2")]
messages = format_history_for_chatbot(history)
# [{"role": "user", "content": "Q1"}, {"role": "assistant", "content": "A1"}, ...]
```

##### `format_session_metadata(session_id, image_loaded, turn_count) -> str`
Format session metadata for display.

**Returns**: Formatted markdown string

---

### Topic Generator

##### `generate_visual_topic_suggestions(vqa_engine, image) -> List[str]`
Generate guided visual topic suggestions.

**Parameters**:
- `vqa_engine`: VisualQAEngine instance
- `image`: PIL Image object

**Returns**: List of 1-4 single-word topic suggestions

**Example**:
```python
topics = generate_visual_topic_suggestions(engine, image)
# ['car', 'tree', 'building', 'person']
```

---

## Constants

### Error Messages

```python
ERROR_MESSAGES = {
    "NO_IMAGE": "⚠️ Please upload an image first before asking questions.",
    "EMPTY_QUESTION": "⚠️ Please enter a question.",
    "NO_IMAGE_UPLOADED": "⚠️ No image uploaded."
}
```

### Success Messages

```python
SUCCESS_MESSAGES = {
    "IMAGE_UPLOADED": "✅ Image uploaded successfully! You can now ask questions about this image.",
    "CONVERSATION_RESET": "🔄 Conversation reset. Please upload a new image.",
    "CHAT_CLEARED": "💬 Chat cleared. Image retained.",
    "IMAGE_REMOVED": "🖼️ Image removed. Chat history retained."
}
```

### Question Types

```python
QUESTION_TYPES = [
    "Object Presence",
    "Object Attribute (Color / Shape)",
    "Scene Understanding",
    "Yes / No Verification"
]
```

---

## Environment Variables

All configuration can be overridden via environment variables:

```bash
# Model Configuration
VQA_MODEL_NAME=Salesforce/blip-vqa-base
VQA_DEVICE=auto
VQA_MAX_ANSWER_LENGTH=50

# Server Configuration
GRADIO_SERVER_NAME=0.0.0.0
GRADIO_SERVER_PORT=7860
GRADIO_SHARE=false
MAX_CONCURRENT_USERS=10

# UI Configuration
MAX_TOPIC_SUGGESTIONS=4
APP_TITLE=Visual Conversational Intelligence Engine

# Logging
LOG_LEVEL=INFO
```

---

## Usage Examples

### Basic Usage

```python
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from services.question_handler import process_question
from PIL import Image

# Initialize components
engine = VisualQAEngine()
memory = SessionMemory()

# Create session
session_id = memory.create_session()

# Upload image
img = Image.open("photo.jpg")
memory.store_image(session_id, img)

# Ask questions
answer1, history = process_question(engine, memory, session_id, "What is in the image?")
answer2, history = process_question(engine, memory, session_id, "What color is it?")

print(f"Q1: {history[0][0]} -> A1: {history[0][1]}")
print(f"Q2: {history[1][0]} -> A2: {history[1][1]}")
```

### Custom Configuration

```python
import os
from config.settings import AppConfig

# Override configuration
os.environ['VQA_MODEL_NAME'] = 'custom-model'
os.environ['MAX_ANSWER_LENGTH'] = '100'

# Validate and display
AppConfig.validate()
print(AppConfig.display())
```

### Programmatic Interface Creation

```python
from ui.interface import create_gradio_interface
from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine

engine = VisualQAEngine()
memory = SessionMemory()

demo = create_gradio_interface(engine, memory)
demo.launch(server_port=7860)
```

# Enterprise-Level Refactoring Prompt Template

Use this prompt to refactor any monolithic Python application (especially Gradio/Streamlit/Flask apps) into an enterprise-level, modular structure.

---

## The Prompt

```
You are an experienced enterprise project developer and maintainer. I need you to refactor my monolithic Python application into an enterprise-level, modular, and configurable project structure.

### Current State:
- I have all code in a single file (e.g., app.py)
- The application is perfectly working
- [DESCRIBE YOUR APP: e.g., "It's a Gradio app for visual question answering using BLIP model"]

### Requirements:

1. **Preserve Functionality**
   - The app MUST work exactly as it does now
   - Do NOT change any business logic
   - Do NOT break existing features
   - Keep the same entry point file name (e.g., app.py for Hugging Face Spaces)

2. **Project Structure**
   Create a clean, modular structure with these folders:
   ```
   project-name/
   ├── app.py                    # Entry point (minimal, imports from main.py)
   ├── main.py                   # Main application logic
   ├── requirements.txt          # Dependencies with proper versioning
   ├── .env.example             # Environment variable template
   ├── .gitignore               # Git ignore file
   │
   ├── config/                   # Configuration management
   │   ├── __init__.py
   │   ├── settings.py          # Environment-based configuration
   │   └── constants.py         # Application constants
   │
   ├── core/                     # Core business logic
   │   ├── __init__.py
   │   └── [your core modules]
   │
   ├── services/                 # Business services layer
   │   ├── __init__.py
   │   └── [service modules]
   │
   ├── ui/                       # User interface components
   │   ├── __init__.py
   │   ├── components.py        # Reusable UI components
   │   ├── event_handlers.py    # Event handling logic
   │   ├── interface.py         # Main interface assembly
   │   └── styles.py            # CSS/styling
   │
   ├── utils/                    # Utility functions
   │   ├── __init__.py
   │   ├── validators.py        # Input validation
   │   ├── formatters.py        # Data formatting
   │   └── [other utilities]
   │
   ├── docs/                     # Documentation
   │   ├── ARCHITECTURE.md      # System architecture
   │   ├── DEPLOYMENT.md        # Deployment guide
   │   └── API.md               # API documentation
   │
   ├── backup/                   # Backup of original code
   │   └── app_original_working.py
   │
   ├── README.md                # Project documentation
   ├── CHANGELOG.md             # Version history
   └── LICENSE                  # License file
   ```

3. **Configuration Management**
   - Create environment-based configuration in `config/settings.py`
   - Use environment variables for all configurable properties
   - Provide `.env.example` with all available settings
   - Support defaults for all configurations

4. **Code Organization Principles**
   - **Separation of Concerns**: Each module has a single responsibility
   - **Dependency Injection**: Pass dependencies explicitly
   - **Pure Functions**: Business logic should be stateless where possible
   - **Type Hints**: Add type hints throughout
   - **No Emojis**: Keep code professional (no emojis in UI/messages unless explicitly requested)

5. **Entry Point Strategy**
   - Keep original entry point file (e.g., app.py) for deployment compatibility
   - Make it minimal: just import and call main() from main.py
   - Example:
     ```python
     """
     Entry point for deployment.
     """
     from main import main
     
     if __name__ == "__main__":
         main()
     ```

6. **Documentation Requirements**
   Create comprehensive documentation:
   - **README.md**: Project overview, features, quick start, installation
   - **ARCHITECTURE.md**: System design, module descriptions, data flow
   - **DEPLOYMENT.md**: Platform-specific deployment instructions
   - **API.md**: API reference for all modules and functions
   - **CHANGELOG.md**: Version history and changes

7. **Dependencies Management**
   - Update requirements.txt with proper version constraints
   - Use compatible version ranges (e.g., `>=4.0.0,<5.0.0`)
   - For deployment platforms (like Hugging Face), match their default versions
   - Example for Gradio on Hugging Face: use `gradio==6.5.1` or just `gradio`

8. **Backup Strategy**
   - Create `backup/` folder
   - Save original working code as `backup/app_original_working.py`
   - This ensures we can always revert if needed

9. **Framework-Specific Considerations**
   
   **For Gradio Apps (6.x):**
   - Event handlers must return tuple/list of outputs, NOT dicts
   - Match output order with `.change(outputs=[...])` specification
   - Move `css` parameter from `gr.Blocks()` to `.launch()` in Gradio 6.x
   - Example:
     ```python
     def toggle_mode(mode):
         is_advanced = (mode == "Advanced")
         return (
             gr.update(visible=is_advanced),      # output 1
             gr.update(visible=not is_advanced),  # output 2
             gr.update(visible=not is_advanced),  # output 3
         )
     ```

   **For Hugging Face Spaces:**
   - Entry point must be `app.py`
   - Match Gradio version (use `gradio==6.5.1` or `gradio`)
   - Ensure all folders have `__init__.py` files

10. **Testing Considerations**
    - Ensure app can be tested locally: `python app.py`
    - Verify all features work identically
    - Test both basic and advanced modes (if applicable)
    - Check all event handlers and UI interactions

### Step-by-Step Process:

1. **Analyze Current Code**
   - Read the entire monolithic file
   - Identify distinct responsibilities
   - Map out dependencies

2. **Create Directory Structure**
   - Create all folders with `__init__.py` files
   - Set up configuration management

3. **Extract Core Logic**
   - Move business logic to `core/`
   - Create service layer in `services/`
   - Extract utilities to `utils/`

4. **Refactor UI Components**
   - Split UI into reusable components
   - Separate event handlers
   - Organize interface assembly

5. **Create Configuration System**
   - Environment-based settings
   - Constants and enums
   - Default values

6. **Update Entry Points**
   - Create minimal `app.py`
   - Build comprehensive `main.py`
   - Ensure deployment compatibility

7. **Generate Documentation**
   - Write comprehensive README
   - Document architecture
   - Create deployment guides
   - API reference

8. **Update Dependencies**
   - Review all imports
   - Update requirements.txt
   - Ensure version compatibility

9. **Backup Original**
   - Save working code to backup/
   - Preserve for reference

10. **Verify Functionality**
    - Test all features
    - Ensure identical behavior
    - Check deployment compatibility

### Important Notes:

- **DO NOT** change business logic or algorithms
- **DO NOT** add new features unless requested
- **DO NOT** use excessive emojis in code/UI
- **DO** maintain exact same functionality
- **DO** preserve original working code as backup
- **DO** ensure deployment platform compatibility
- **DO** use professional, clean code style

### Expected Deliverables:

1. Complete modular project structure
2. All code split into appropriate modules
3. Configuration management system
4. Comprehensive documentation
5. Updated requirements.txt
6. Backup of original code
7. Deployment-ready application

### Framework Version Compatibility:

If deploying to specific platforms, ensure version compatibility:
- **Hugging Face Spaces**: Use their default versions (e.g., Gradio 6.5.1)
- **Local Development**: Use stable, compatible versions
- **Production**: Pin specific versions for stability

### Post-Refactoring Checklist:

- [ ] All original features work identically
- [ ] Code is organized into logical modules
- [ ] Configuration is environment-based
- [ ] Documentation is comprehensive
- [ ] Dependencies are properly versioned
- [ ] Original code is backed up
- [ ] Entry point is deployment-compatible
- [ ] No emojis in code (unless requested)
- [ ] All event handlers return correct output format
- [ ] App can be deployed to target platform

### Example Command to Test:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Should work identically to original
```

Now, please refactor my application following this structure and requirements.
```

---

## Key Architectural Decisions Made in This Project

### 1. **Layered Architecture**
```
Presentation Layer (ui/)
    ↓
Service Layer (services/)
    ↓
Core Business Logic (core/)
    ↓
Data/Configuration (config/)
```

### 2. **Module Responsibilities**

**config/**
- `settings.py`: Environment-based configuration using `os.getenv()`
- `constants.py`: Application-wide constants, enums, messages

**core/**
- `session_memory.py`: Session state management
- `vqa_engine.py`: Model inference wrapper

**services/**
- `question_handler.py`: Business logic orchestration

**ui/**
- `components.py`: Reusable UI component factories
- `event_handlers.py`: Event handling with dependency injection
- `interface.py`: Main interface assembly
- `styles.py`: CSS styling

**utils/**
- `validators.py`: Input validation
- `formatters.py`: Data formatting
- `topic_generator.py`: Helper functions

### 3. **Design Patterns Used**

**Factory Pattern**
```python
def create_event_handlers(vqa_engine, session_memory):
    """Factory for event handlers with closures"""
    def handler(inputs):
        # Has access to vqa_engine and session_memory
        pass
    return {"handler": handler}
```

**Dependency Injection**
```python
# main.py
vqa_engine = VisualQAEngine()
session_memory = SessionMemory()
interface = create_gradio_interface(vqa_engine, session_memory)
```

**Pure Functions**
```python
# services/question_handler.py
def process_question(engine, memory, session_id, question):
    """Pure function - no side effects except through passed objects"""
    pass
```

### 4. **Configuration Pattern**

```python
# config/settings.py
class AppConfig:
    APP_TITLE = os.getenv("APP_TITLE", "Default Title")
    MODEL_NAME = os.getenv("VQA_MODEL_NAME", "Salesforce/blip-vqa-base")
    DEVICE = os.getenv("VQA_DEVICE", "auto")
```

### 5. **Entry Point Pattern**

**app.py** (Minimal for deployment)
```python
from main import main

if __name__ == "__main__":
    main()
```

**main.py** (Full initialization)
```python
def main():
    config = AppConfig()
    vqa_engine = VisualQAEngine(config.MODEL_NAME, config.DEVICE)
    session_memory = SessionMemory()
    interface = create_gradio_interface(vqa_engine, session_memory)
    interface.launch(server_port=config.SERVER_PORT)
```

### 6. **Gradio 6.x Event Handler Pattern**

**WRONG (Gradio 4.x style):**
```python
def handler():
    return {
        "component1": gr.update(value="x"),
        "component2": gr.update(value="y")
    }
```

**CORRECT (Gradio 6.x style):**
```python
def handler():
    return (
        gr.update(value="x"),  # component1
        gr.update(value="y"),  # component2
    )

# Wire it up matching the order
component.change(
    fn=handler,
    outputs=[component1, component2]  # Same order as return tuple
)
```

### 7. **Error Message Pattern**

```python
# config/constants.py
ERROR_MESSAGES = {
    "NO_IMAGE": "Please upload an image first before asking questions.",
    "EMPTY_QUESTION": "Please enter a question.",
}

# Usage in services
from config.constants import ERROR_MESSAGES
return ERROR_MESSAGES["NO_IMAGE"]
```

### 8. **Type Hints Pattern**

```python
from typing import Optional, List, Tuple, Dict, Any
from PIL import Image

def process_question(
    engine: VisualQAEngine,
    memory: SessionMemory,
    session_id: str,
    question: str
) -> Tuple[str, List[Tuple[str, str]]]:
    """Process a question and return answer with history."""
    pass
```

---

## Common Issues and Solutions

### Issue 1: Gradio Version Conflict on Hugging Face
**Problem:** `ERROR: Cannot install gradio==4.16.0 and gradio==6.5.1`

**Solution:**
```txt
# requirements.txt
gradio==6.5.1  # Match Hugging Face default
# OR
gradio  # Let platform decide
```

### Issue 2: Event Handler Returns Wrong Format
**Problem:** `ValueError: function didn't return enough output values`

**Solution:** Return tuple/list, not dict
```python
# WRONG
return {"comp1": gr.update(), "comp2": gr.update()}

# CORRECT
return (gr.update(), gr.update())
```

### Issue 3: CSS Parameter Warning in Gradio 6.x
**Problem:** `UserWarning: css parameter moved to launch()`

**Solution:**
```python
# OLD (Gradio 4.x)
with gr.Blocks(css=CUSTOM_CSS) as demo:
    pass
demo.launch()

# NEW (Gradio 6.x)
with gr.Blocks() as demo:
    pass
demo.launch(css=CUSTOM_CSS)
```

### Issue 4: Module Import Errors
**Problem:** `ModuleNotFoundError: No module named 'config'`

**Solution:** Ensure all folders have `__init__.py`:
```
config/__init__.py
core/__init__.py
services/__init__.py
ui/__init__.py
utils/__init__.py
```

---

## Files to Always Include

### Minimal Deployment Package
```
app.py
main.py
requirements.txt
config/
core/
services/
ui/
utils/
```

### Full Professional Package
```
(All above, plus:)
README.md
CHANGELOG.md
LICENSE
.env.example
.gitignore
docs/
backup/
```

---

## Reusable Code Templates

### Template: config/settings.py
```python
import os
from typing import Optional

class AppConfig:
    """Application configuration from environment variables."""
    
    # App Info
    APP_TITLE: str = os.getenv("APP_TITLE", "My Application")
    APP_DESCRIPTION: str = os.getenv("APP_DESCRIPTION", "Description here")
    
    # Model Config
    MODEL_NAME: str = os.getenv("MODEL_NAME", "default-model")
    DEVICE: str = os.getenv("DEVICE", "auto")
    
    # Server Config
    SERVER_PORT: int = int(os.getenv("SERVER_PORT", "7860"))
    MAX_CONCURRENT_USERS: int = int(os.getenv("MAX_CONCURRENT_USERS", "10"))
    
    @classmethod
    def validate(cls) -> bool:
        """Validate configuration."""
        return True
```

### Template: main.py
```python
from config.settings import AppConfig
from core.your_engine import YourEngine
from core.your_memory import YourMemory
from ui.interface import create_interface

def main():
    """Main application entry point."""
    print("Initializing application...")
    
    # Load configuration
    config = AppConfig()
    
    # Initialize core components
    engine = YourEngine(config.MODEL_NAME, config.DEVICE)
    memory = YourMemory()
    
    # Create interface
    interface = create_interface(engine, memory)
    
    # Launch
    print(f"Launching {config.APP_TITLE}...")
    interface.launch(
        server_port=config.SERVER_PORT,
        server_name="0.0.0.0",
        share=False
    )

if __name__ == "__main__":
    main()
```

### Template: ui/event_handlers.py
```python
import gradio as gr
from typing import Dict, Callable

def create_event_handlers(engine, memory) -> Dict[str, Callable]:
    """Factory for event handlers with dependency injection."""
    
    def handler_1(input1, input2):
        """Handle event 1."""
        # Process with engine and memory
        result = engine.process(input1)
        memory.store(result)
        
        # Return tuple matching outputs order
        return (
            gr.update(value=result),  # output1
            gr.update(visible=True),  # output2
        )
    
    def handler_2(input1):
        """Handle event 2."""
        result = memory.get(input1)
        return result  # Single output
    
    return {
        "handler_1": handler_1,
        "handler_2": handler_2,
    }
```

---

## Quick Reference Checklist

When refactoring any project:

- [ ] Create folder structure with `__init__.py` files
- [ ] Extract configuration to `config/settings.py`
- [ ] Move constants to `config/constants.py`
- [ ] Split core logic into `core/` modules
- [ ] Create service layer in `services/`
- [ ] Organize UI into `ui/` components
- [ ] Extract utilities to `utils/`
- [ ] Create minimal `app.py` entry point
- [ ] Build comprehensive `main.py`
- [ ] Update `requirements.txt` with versions
- [ ] Create `.env.example`
- [ ] Write `README.md`
- [ ] Document architecture in `docs/ARCHITECTURE.md`
- [ ] Create deployment guide in `docs/DEPLOYMENT.md`
- [ ] Add API docs in `docs/API.md`
- [ ] Backup original code to `backup/`
- [ ] Add `.gitignore`
- [ ] Create `CHANGELOG.md`
- [ ] Add `LICENSE`
- [ ] Remove emojis from code
- [ ] Add type hints
- [ ] Test all functionality
- [ ] Verify deployment compatibility

---

## Summary

This template provides a complete, reusable approach to refactoring monolithic Python applications into enterprise-level, modular structures. Use the main prompt at the top, reference the architectural decisions, and follow the checklist to ensure consistent, professional results across all projects.

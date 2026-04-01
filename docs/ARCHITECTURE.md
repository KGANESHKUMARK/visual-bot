# Architecture Documentation

## System Overview

The Visual Conversational Intelligence Engine is built with a modular, enterprise-grade architecture that separates concerns and enables easy maintenance, testing, and deployment.

## Directory Structure

```
visual-bot-optimized/
├── config/                 # Configuration management
│   ├── __init__.py
│   ├── settings.py        # Environment-based configuration
│   └── constants.py       # Application constants
│
├── core/                  # Core business logic
│   ├── __init__.py
│   ├── session_memory.py  # Session state management
│   └── vqa_engine.py      # Vision-Language Model wrapper
│
├── services/              # Business services
│   ├── __init__.py
│   └── question_handler.py # Question processing logic
│
├── ui/                    # User interface layer
│   ├── __init__.py
│   ├── components.py      # Reusable UI components
│   ├── event_handlers.py  # Event handling logic
│   ├── interface.py       # Main Gradio interface
│   └── styles.py          # CSS styles
│
├── utils/                 # Utility functions
│   ├── __init__.py
│   ├── formatters.py      # Data formatting utilities
│   ├── topic_generator.py # Topic suggestion generator
│   └── validators.py      # Input validation
│
├── docs/                  # Documentation
│   ├── ARCHITECTURE.md    # This file
│   ├── DEPLOYMENT.md      # Deployment guide
│   └── API.md             # API documentation
│
├── main.py               # Application entry point
├── app.py                # Legacy monolithic file (kept for reference)
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variable template
└── README.md             # Project overview
```

## Architecture Layers

### 1. Configuration Layer (`config/`)

**Purpose**: Centralized configuration management with environment variable support.

- **`settings.py`**: Main configuration class with environment variable overrides
- **`constants.py`**: Immutable application constants

**Key Features**:
- Environment-based configuration
- Validation on startup
- Type-safe configuration access
- Easy deployment customization

### 2. Core Layer (`core/`)

**Purpose**: Core business logic independent of UI or external services.

- **`session_memory.py`**: Manages user session state
  - Image storage
  - Conversation history
  - Session lifecycle management

- **`vqa_engine.py`**: Vision-Language Model wrapper
  - BLIP model initialization
  - Image-question answering
  - Device management (CPU/GPU)

**Design Principles**:
- Pure functions where possible
- No UI dependencies
- Testable in isolation
- REST-style interfaces

### 3. Services Layer (`services/`)

**Purpose**: Orchestrates core components to implement business workflows.

- **`question_handler.py`**: Question processing workflows
  - Image upload handling
  - Question validation and processing
  - Session reset operations
  - Metadata retrieval

**Design Principles**:
- Stateless operations
- Clear input/output contracts
- Error handling
- Separation from UI logic

### 4. UI Layer (`ui/`)

**Purpose**: Gradio-based user interface.

- **`components.py`**: Reusable UI components
- **`event_handlers.py`**: Event handling logic
- **`interface.py`**: Main interface assembly
- **`styles.py`**: CSS styling

**Design Principles**:
- Component-based architecture
- Separation of concerns
- Event-driven design
- Responsive layout

### 5. Utilities Layer (`utils/`)

**Purpose**: Shared utility functions.

- **`validators.py`**: Input validation
- **`formatters.py`**: Data formatting
- **`topic_generator.py`**: Topic suggestion generation

## Data Flow

```
User Input (Image/Question)
    ↓
UI Layer (Gradio Components)
    ↓
Event Handlers
    ↓
Services Layer (Business Logic)
    ↓
Core Layer (VQA Engine + Session Memory)
    ↓
Response
    ↓
UI Layer (Display)
```

## Key Design Patterns

### 1. Dependency Injection
- Components receive dependencies through constructors
- Enables easy testing and mocking

### 2. Factory Pattern
- Event handlers created via factory function
- Encapsulates handler creation logic

### 3. Singleton Pattern
- Configuration accessed as class methods
- Single source of truth for settings

### 4. Strategy Pattern
- Different question types handled uniformly
- Extensible for new question types

## Session Management

Sessions are managed in-memory with the following lifecycle:

1. **Creation**: New session ID generated on app load
2. **Image Upload**: Image stored in session
3. **Question Processing**: Questions answered using stored image
4. **History Tracking**: Q&A pairs stored in session
5. **Reset**: Session data cleared on user request

## Configuration Management

Configuration follows a hierarchy:

1. **Default Values**: Defined in `settings.py`
2. **Environment Variables**: Override defaults
3. **Validation**: Checked on startup

Example:
```python
# Default
MODEL_NAME = "Salesforce/blip-vqa-base"

# Override via environment
export VQA_MODEL_NAME="custom-model"
```

## Extensibility Points

### Adding New Features

1. **New Question Type**:
   - Add to `QUESTION_TYPES` in `constants.py`
   - Update `QUESTION_TYPE_EXAMPLES`
   - No code changes needed

2. **New Configuration**:
   - Add to `AppConfig` in `settings.py`
   - Add to `.env.example`
   - Use throughout codebase

3. **New UI Component**:
   - Add to `components.py`
   - Wire in `interface.py`
   - Add event handler if needed

4. **New Service**:
   - Create in `services/`
   - Import in relevant modules
   - Add tests

## Testing Strategy

### Unit Tests
- Test core components in isolation
- Mock external dependencies
- Focus on business logic

### Integration Tests
- Test service layer workflows
- Verify component interactions
- Use test fixtures

### UI Tests
- Test event handlers
- Verify UI state changes
- Use Gradio test utilities

## Performance Considerations

1. **Model Loading**: One-time on startup
2. **Image Storage**: In-memory (consider Redis for production)
3. **Session Cleanup**: Manual reset (consider TTL for production)
4. **Concurrent Users**: Configurable via `MAX_CONCURRENT_USERS`

## Security Considerations

1. **Input Validation**: All inputs validated
2. **Session Isolation**: Each session independent
3. **Resource Limits**: Configurable user limits
4. **No Persistent Storage**: Sessions cleared on restart

## Deployment Architecture

```
Hugging Face Spaces
    ↓
Docker Container
    ↓
Python Runtime
    ↓
Gradio Server (Port 7860)
    ↓
Application (main.py)
```

## Future Enhancements

1. **Persistent Storage**: Database for session history
2. **Authentication**: User login system
3. **Analytics**: Usage tracking and metrics
4. **Multi-model Support**: Switch between VQA models
5. **API Endpoints**: REST API for programmatic access
6. **Batch Processing**: Multiple images at once
7. **Export Functionality**: Download conversation history

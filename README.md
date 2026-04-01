---
title: Visualbot
emoji: 🐨
colorFrom: green
colorTo: green
sdk: gradio
sdk_version: 6.10.0
app_file: app.py
pinned: false
---

# Vivekanandha Visual Intelligence Platform

[![Gradio](https://img.shields.io/badge/Gradio-4.16.0-orange)](https://gradio.app/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![BLIP](https://img.shields.io/badge/Model-BLIP--VQA-purple)](https://huggingface.co/Salesforce/blip-vqa-base)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

An AI-powered visual question answering platform built for **Vivekanandha Educational Institutions**. Upload any image and ask questions about it using natural language. The system uses Salesforce's BLIP model for accurate, context-aware visual understanding.

---

## Features

- **Visual Question Answering** -- Upload an image and ask any question; the AI analyzes and responds
- **Multi-Turn Conversations** -- Ask follow-up questions with full context retention
- **Session Isolation** -- Each user gets an independent session with private conversation history
- **Dual Mode Interface** -- Live Mode (production) and Research Mode (advanced analysis)
- **Floating V-Bot Chatbot** -- Compact, modern chatbot overlay on the college website
- **Smart Quick Questions** -- Toggleable suggestion pills via "?" button for common queries
- **Dark Theme** -- Professional dark UI with proper Gradio theme integration
- **Responsive Design** -- Works across desktop and mobile devices

---

## Live Mode

The primary interface presents the **Vivekanandha Educational Institutions** website with an integrated AI chatbot:

- **College Website Sections** -- Hero, Leadership, Rankings, Institutions, Events, Quick Links, Digital Services, Contact, Footer
- **V-Bot Floating Chatbot** -- Small "V" button (bottom-right) opens a compact chat modal
- **Image Upload** -- Auto-processes on selection (no separate upload button needed)
- **Quick Questions** -- Click the "?" button to reveal/hide suggestion pills
- **Chat History** -- Full conversation with styled user/bot bubbles

## Research Mode

The original research interface with Basic and Advanced sub-modes for detailed VQA analysis, topic suggestions, and metadata inspection.

---

## Quick Start

```bash
# 1. Clone and enter directory
git clone <repository-url>
cd visual-bot-optimized

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python app.py

# 4. Open browser
# http://localhost:7860
```

---

## Project Structure

```
visual-bot-optimized/
|-- app.py                          # Entry point
|-- main.py                         # Application bootstrap
|-- requirements.txt                # Python dependencies
|-- README.md                       # This file
|
|-- config/
|   |-- settings.py                 # Environment-based configuration
|   +-- constants.py                # Application constants
|
|-- core/
|   |-- vqa_engine.py               # BLIP VQA model wrapper
|   |-- mock_vqa_engine.py          # Lightweight mock for UI testing
|   +-- session_memory.py           # Session state management
|
|-- services/
|   +-- question_handler.py         # Question processing and image upload logic
|
|-- ui/
|   |-- app_interface.py            # Top-level tabbed layout (Live + Research)
|   |-- live_interface.py           # V-Bot floating chatbot interface
|   |-- live_styles.py              # Live Mode CSS (dark theme, components)
|   |-- live_components_vivekanandha.py  # College website HTML sections
|   |-- live_event_handlers.py      # Live Mode event handlers
|   |-- interface.py                # Research Mode Gradio interface
|   |-- components.py               # Research Mode UI components
|   |-- event_handlers.py           # Research Mode event handlers
|   +-- styles.py                   # Global CSS (tabs, research styling)
|
|-- utils/
|   |-- formatters.py               # Chat history formatting (tuples for Gradio 4.16)
|   |-- validators.py               # Input validation
|   +-- topic_generator.py          # AI topic suggestions
|
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- DEPLOYMENT.md
|   +-- API.md
|
|-- backup/                         # Original monolithic app backups
|-- archive/                        # Archived unused files (old iterations)
+-- LICENSE
```

---

## Configuration

Configure via environment variables or defaults in `config/settings.py`:

| Variable | Default | Description |
|---|---|---|
| `VQA_MODEL_NAME` | `Salesforce/blip-vqa-base` | HuggingFace model identifier |
| `VQA_DEVICE` | `cpu` | Inference device (`cpu`, `cuda`, `auto`) |
| `VQA_MAX_ANSWER_LENGTH` | `50` | Maximum answer token length |
| `GRADIO_SERVER_NAME` | `0.0.0.0` | Server bind address |
| `GRADIO_SERVER_PORT` | `7860` | Server port |
| `MAX_CONCURRENT_USERS` | `10` | Max simultaneous users |

---

## Tech Stack

| Component | Technology |
|---|---|
| **UI Framework** | Gradio 4.16.0 |
| **VQA Model** | Salesforce BLIP-VQA-Base |
| **Deep Learning** | PyTorch |
| **Image Processing** | Pillow |
| **Model Hub** | HuggingFace Transformers |
| **Theme** | Custom Gradio dark theme (Inter font) |

---

## Work Completed

### UI/UX Improvements
- Refactored monolithic `app.py` into modular enterprise architecture
- Built Live Mode with full Vivekanandha college website integration
- Designed floating V-Bot chatbot with compact modal overlay
- Implemented auto-upload (image processes on selection, no separate button)
- Created innovative "?" toggle button for quick question suggestions
- Removed all emojis from UI components for professional appearance
- Replaced emoji placeholders with CSS-styled text badges (gradient circles, pills, squares)
- Built premium pill-style tab bar with gradient active state

### Dark Theme
- Implemented proper Gradio dark theme via `gr.themes.Base().set(...)` 
- Fixed white-on-white text visibility across all components
- Styled chatbot bubbles (blue tint for user, subtle gray for bot)
- Dark input fields with light text and proper placeholder colors
- Status messages in green (#10b981) for successful operations

### Branding
- Replaced all College references with Vivekanandha Educational Institutions
- Updated browser tab title to "Vivekanandha Visual Intelligence Platform"
- College sections: Leadership, Rankings, 8 Institutions, Events, Quick Links, Digital Services, Contact

### Code Quality
- Fixed Gradio 4.16 compatibility (tuple format for Chatbot, not dicts)
- Fixed CSS conflicts with Gradio's native visibility system
- Archived 24 unused files (old iterations, legacy code, outdated docs)
- Cleaned up `__pycache__` directories
- Added mock VQA engine for lightweight UI testing

### Bug Fixes
- Fixed broken CSS from orphaned property blocks
- Fixed chat history format (`format_history_for_chatbot` returns tuples)
- Fixed modal visibility (no `display` overrides fighting Gradio)
- Fixed floating button horizontal stretching
- Resolved port binding conflicts
- Added `accelerate` dependency for memory-optimized model loading

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## Links

- **Model**: [Salesforce/blip-vqa-base](https://huggingface.co/Salesforce/blip-vqa-base)
- **Gradio Docs**: [gradio.app/docs](https://gradio.app/docs)
- **HuggingFace Spaces**: [huggingface.co/spaces](https://huggingface.co/spaces)

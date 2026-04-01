"""
VISUAL CONVERSATIONAL INTELLIGENCE ENGINE
==========================================
Entry point for Hugging Face Spaces deployment.

This file maintains backward compatibility with existing deployments
while using the new modular architecture.

For local development and new deployments, use main.py instead.

Architecture:
- Session-based image memory (stored once, queried multiple times)
- Vision-Language Model (BLIP) for image-question answering
- REST-style core logic (pure functions)
- Gradio UI for demonstration

Academic Purpose:
Demonstrates AI system design for visual question answering with
conversational context, suitable for research evaluation.
"""

from main import main


if __name__ == "__main__":
    main()

"""
VISUAL CONVERSATIONAL INTELLIGENCE ENGINE
==========================================
A pluggable, image-grounded multi-turn conversational system.

Architecture:
- Session-based image memory (stored once, queried multiple times)
- Vision-Language Model (BLIP) for image-question answering
- REST-style core logic (pure functions)
- Gradio UI for demonstration

Academic Purpose:
Demonstrates AI system design for visual question answering with
conversational context, suitable for research evaluation.
"""

from core.session_memory import SessionMemory
from core.vqa_engine import VisualQAEngine
from ui.app_interface import create_app_interface
from config.settings import AppConfig


def main():
    """
    Initialize and launch the Visual Conversational Intelligence Engine.

    The application provides two top-level modes:
    - Live Mode:     College website with integrated chatbot (production).
    - Research Mode: Original interface with Basic/Advanced sub-modes.
    """
    print("=" * 60)
    print("VISUAL CONVERSATIONAL INTELLIGENCE ENGINE")
    print("=" * 60)
    
    AppConfig.validate()
    print(AppConfig.display())
    
    print("\n[1/3] Initializing Vision-Language Model...")
    vqa_engine = VisualQAEngine()
    
    print("\n[2/3] Setting up session memory...")
    session_memory = SessionMemory()
    
    print("\n[3/3] Creating Gradio interface...")
    demo, theme, css = create_app_interface(vqa_engine, session_memory)
    
    print("\n" + "=" * 60)
    print("Launching application...")
    print("=" * 60)
    
    # JavaScript to ensure V-Bot button is always visible and floating
    js_fix = """
    function ensureVBotFloating() {
        const vBotBtn = document.getElementById('floating-chat-btn');
        if (vBotBtn) {
            // Force critical positioning properties
            vBotBtn.style.setProperty('position', 'fixed', 'important');
            vBotBtn.style.setProperty('bottom', '80px', 'important');
            vBotBtn.style.setProperty('right', '24px', 'important');
            vBotBtn.style.setProperty('z-index', '99999', 'important');
            vBotBtn.style.setProperty('display', 'flex', 'important');
            vBotBtn.style.setProperty('visibility', 'visible', 'important');
            vBotBtn.style.setProperty('opacity', '1', 'important');
        }
    }
    
    // Run immediately
    ensureVBotFloating();
    
    // Run on DOM ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', ensureVBotFloating);
    } else {
        ensureVBotFloating();
    }
    
    // Monitor for changes and re-apply
    setInterval(ensureVBotFloating, 1000);
    """
    
    demo.launch(
        share=AppConfig.SHARE_LINK,
        server_name=AppConfig.SERVER_NAME,
        server_port=AppConfig.SERVER_PORT,
        theme=theme,
        css=css,
        js=js_fix,
    )


if __name__ == "__main__":
    main()

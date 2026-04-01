"""
Custom CSS styles for the Gradio interface.
"""

CUSTOM_CSS = """
/* Premium Tab Bar */
.main-tabs {
    border: none !important;
    background: transparent !important;
}

.main-tabs > .tab-nav {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
    margin: 0 auto 0 auto !important;
    max-width: 320px !important;
}

.main-tabs > .tab-nav > button {
    background: transparent !important;
    border: none !important;
    border-radius: 8px !important;
    color: rgba(255,255,255,0.5) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 8px 20px !important;
    transition: all 200ms ease !important;
}

.main-tabs > .tab-nav > button.selected {
    background: linear-gradient(135deg, #0066FF 0%, #7C3AED 100%) !important;
    color: white !important;
    font-weight: 600 !important;
    box-shadow: 0 2px 8px rgba(0, 102, 255, 0.3) !important;
}

.main-tabs > .tab-nav > button:hover:not(.selected) {
    background: rgba(255,255,255,0.06) !important;
    color: rgba(255,255,255,0.8) !important;
}

/* Research Tab Styling */
.mode-selector {font-size: 14px; font-weight: 600;}
.topic-chip {margin: 4px; padding: 6px 14px; border-radius: 20px; background: rgba(0,102,255,0.1); border: 1px solid rgba(0,102,255,0.2); cursor: pointer; color: #0066FF; font-size: 0.85rem; transition: all 200ms ease;}
.topic-chip:hover {background: rgba(0,102,255,0.2);}
.capability-box {background: rgba(255,255,255,0.03); padding: 16px; border-radius: 12px; margin: 8px 0; border: 1px solid rgba(255,255,255,0.08);}
.metadata-box {background: rgba(255,255,255,0.03); padding: 12px; border-radius: 8px; font-family: 'Inter', monospace; border: 1px solid rgba(255,255,255,0.08);}
"""

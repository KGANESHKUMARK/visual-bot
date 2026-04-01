"""
CSS styles for Live/Prod mode - College website with floating chatbot assistant.
"""

LIVE_CSS = """
/* ========================================
   LIVE MODE - College Website + Floating Chatbot
   ======================================== */

/* Root variables */
:root {
    --primary: #1a237e;
    --primary-light: #283593;
    --secondary: #0d47a1;
    --accent: #00838f;
    --accent-light: #00acc1;
    --bg-light: #f5f7fa;
    --bg-white: #ffffff;
    --text-dark: #1a1a2e;
    --text-muted: #5a6275;
    --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.08);
    --shadow-md: 0 4px 16px rgba(0, 0, 0, 0.12);
    --shadow-lg: 0 8px 32px rgba(0, 0, 0, 0.16);
    --shadow-xl: 0 12px 48px rgba(0, 0, 0, 0.2);
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-full: 50%;
}

/* Global overrides for Live mode tab */
.live-mode-container {
    font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: var(--bg-light);
    min-height: 100vh;
    position: relative;
}

/* ---- Hero Section ---- */
.hero-section {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 50%, var(--accent) 100%);
    color: white;
    padding: 48px 32px;
    border-radius: var(--radius-lg);
    margin-bottom: 24px;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.hero-section::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.05) 0%, transparent 70%);
    animation: pulse-bg 8s ease-in-out infinite;
}

@keyframes pulse-bg {
    0%, 100% { transform: scale(1); opacity: 0.5; }
    50% { transform: scale(1.1); opacity: 0.8; }
}

.hero-section h1 {
    font-size: 2.2em;
    font-weight: 700;
    margin-bottom: 8px;
    position: relative;
    letter-spacing: -0.5px;
}

.hero-section p {
    font-size: 1.1em;
    opacity: 0.9;
    position: relative;
    max-width: 600px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ---- Feature Cards ---- */
.features-row {
    margin-bottom: 24px;
}

.feature-card {
    background: var(--bg-white);
    border-radius: var(--radius-md);
    padding: 24px 20px;
    box-shadow: var(--shadow-sm);
    text-align: center;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    border: 1px solid rgba(0, 0, 0, 0.04);
}

.feature-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

.feature-card h3 {
    color: var(--primary);
    font-size: 1.05em;
    font-weight: 600;
    margin-bottom: 6px;
}

.feature-card p {
    color: var(--text-muted);
    font-size: 0.9em;
    line-height: 1.5;
}

/* ---- Chat Section ---- */
.chat-section {
    background: var(--bg-white);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-md);
    overflow: hidden;
    border: 1px solid rgba(0, 0, 0, 0.06);
}

.chat-section-header {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
    color: white;
    padding: 16px 24px;
    border-radius: var(--radius-md) var(--radius-md) 0 0;
}

.chat-section-header h3 {
    margin: 0;
    font-size: 1.1em;
    font-weight: 600;
}

.chat-section-header p {
    margin: 4px 0 0 0;
    font-size: 0.85em;
    opacity: 0.85;
}

/* ---- Image Upload Area ---- */
.live-upload-area {
    background: var(--bg-light);
    border: 2px dashed rgba(26, 35, 126, 0.2);
    border-radius: var(--radius-md);
    padding: 12px;
    transition: border-color 0.2s ease, background 0.2s ease;
}

.live-upload-area:hover {
    border-color: var(--accent);
    background: rgba(0, 131, 143, 0.03);
}

/* ---- Chat Messages ---- */
.live-chatbot .message {
    border-radius: var(--radius-md);
    padding: 12px 16px;
    margin-bottom: 8px;
    line-height: 1.5;
}

/* ---- Input Area ---- */
.live-input-area textarea {
    border-radius: var(--radius-md) !important;
    border: 2px solid #e0e5ec !important;
    padding: 12px 16px !important;
    font-size: 0.95em !important;
    transition: border-color 0.2s ease !important;
}

.live-input-area textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(0, 131, 143, 0.1) !important;
}

/* ---- Buttons ---- */
.live-send-btn {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    font-weight: 600 !important;
    font-size: 0.95em !important;
    padding: 10px 24px !important;
    transition: opacity 0.2s ease, transform 0.1s ease !important;
    box-shadow: var(--shadow-sm) !important;
}

.live-send-btn:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
    box-shadow: var(--shadow-md) !important;
}

.live-send-btn:active {
    transform: translateY(0) !important;
}

.live-reset-btn {
    background: transparent !important;
    color: var(--text-muted) !important;
    border: 2px solid #e0e5ec !important;
    border-radius: var(--radius-md) !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}

.live-reset-btn:hover {
    border-color: #c0c5cc !important;
    color: var(--text-dark) !important;
    background: var(--bg-light) !important;
}

/* ---- Topic Chips ---- */
.live-topic-chip {
    background: linear-gradient(135deg, rgba(26, 35, 126, 0.06) 0%, rgba(0, 131, 143, 0.06) 100%) !important;
    color: var(--primary) !important;
    border: 1px solid rgba(26, 35, 126, 0.15) !important;
    border-radius: 20px !important;
    font-size: 0.85em !important;
    font-weight: 500 !important;
    padding: 6px 14px !important;
    transition: all 0.2s ease !important;
}

.live-topic-chip:hover {
    background: linear-gradient(135deg, rgba(26, 35, 126, 0.12) 0%, rgba(0, 131, 143, 0.12) 100%) !important;
    border-color: var(--accent) !important;
    color: var(--accent) !important;
    transform: translateY(-1px) !important;
}

/* ---- Status Badge ---- */
.live-status {
    font-size: 0.85em;
    color: var(--text-muted);
}

/* ---- Footer ---- */
.live-footer {
    text-align: center;
    padding: 20px 16px;
    color: var(--text-muted);
    font-size: 0.85em;
    border-top: 1px solid rgba(0, 0, 0, 0.06);
    margin-top: 24px;
}

.live-footer a {
    color: var(--accent);
    text-decoration: none;
}

/* ---- Image Preview Badge ---- */
.image-status-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 0.8em;
    font-weight: 500;
}

.image-status-badge.loaded {
    background: rgba(46, 125, 50, 0.1);
    color: #2e7d32;
}

.image-status-badge.empty {
    background: rgba(245, 124, 0, 0.1);
    color: #f57c00;
}

/* ---- Responsive ---- */
@media (max-width: 768px) {
    .hero-section {
        padding: 32px 20px;
    }
    .hero-section h1 {
        font-size: 1.6em;
    }
}

/* ---- Tab Styling ---- */
.main-tabs > .tab-nav {
    background: var(--bg-white);
    border-bottom: 2px solid rgba(0, 0, 0, 0.06);
    padding: 0 16px;
}

.main-tabs > .tab-nav > button {
    font-weight: 600;
    font-size: 0.95em;
    padding: 12px 24px;
    border: none;
    color: var(--text-muted);
    transition: all 0.2s ease;
}

.main-tabs > .tab-nav > button.selected {
    color: var(--primary);
    border-bottom: 3px solid var(--primary);
}

/* ========================================
   FLOATING CHATBOT ASSISTANT
   ======================================== */

/* Floating chat button container */
.floating-chat-trigger {
    position: fixed !important;
    bottom: 24px !important;
    right: 24px !important;
    z-index: 1000 !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* Floating chat button with greeting */
#floating-chat-btn,
.chatbot-float-btn {
    position: relative !important;
    width: 70px !important;
    height: 70px !important;
    min-width: 70px !important;
    min-height: 70px !important;
    border-radius: 50% !important;
    background: linear-gradient(135deg, #1a237e 0%, #00838f 100%) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 6px 24px rgba(26, 35, 126, 0.4) !important;
    cursor: pointer !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-size: 36px !important;
    transition: transform 0.3s ease, box-shadow 0.3s ease !important;
    padding: 0 !important;
    animation: pulse 2s ease-in-out infinite !important;
}

/* Waving hand animation */
#floating-chat-btn::before,
.chatbot-float-btn::before {
    content: '👋' !important;
    display: block !important;
    animation: wave 1.5s ease-in-out infinite !important;
}

/* Hi greeting badge */
#floating-chat-btn::after,
.chatbot-float-btn::after {
    content: 'Hi!' !important;
    position: absolute !important;
    top: -8px !important;
    right: -8px !important;
    background: #ff4081 !important;
    color: white !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    padding: 4px 8px !important;
    border-radius: 12px !important;
    box-shadow: 0 2px 8px rgba(255, 64, 129, 0.4) !important;
    animation: bounce 1s ease-in-out infinite !important;
}

@keyframes wave {
    0%, 100% { transform: rotate(0deg); }
    10%, 30% { transform: rotate(14deg); }
    20%, 40% { transform: rotate(-8deg); }
    50%, 70% { transform: rotate(14deg); }
    60%, 80% { transform: rotate(-4deg); }
    90% { transform: rotate(0deg); }
}

@keyframes pulse {
    0%, 100% { box-shadow: 0 6px 24px rgba(26, 35, 126, 0.4); }
    50% { box-shadow: 0 8px 32px rgba(26, 35, 126, 0.6); }
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-4px); }
}

#floating-chat-btn:hover,
.chatbot-float-btn:hover {
    transform: scale(1.1) !important;
    box-shadow: 0 8px 32px rgba(26, 35, 126, 0.5) !important;
    animation: none !important;
}

#floating-chat-btn:active,
.chatbot-float-btn:active {
    transform: scale(0.95) !important;
}

/* Chatbot popup modal */
#chatbot-modal,
.chatbot-popup {
    position: fixed !important;
    bottom: 100px !important;
    right: 24px !important;
    width: 500px !important;
    max-width: calc(100vw - 48px) !important;
    height: auto !important;
    max-height: calc(100vh - 140px) !important;
    background: var(--bg-white) !important;
    border-radius: var(--radius-lg) !important;
    box-shadow: 0 8px 40px rgba(0, 0, 0, 0.25) !important;
    z-index: 999 !important;
    overflow-y: auto !important;
    border: 1px solid rgba(0, 0, 0, 0.08) !important;
    animation: slideUp 0.3s ease-out !important;
    padding: 0 !important;
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Popup header */
.chatbot-popup-header {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    color: white;
    padding: 16px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-radius: var(--radius-lg) var(--radius-lg) 0 0;
}

.chatbot-popup-header h3 {
    margin: 0;
    font-size: 1.1em;
    font-weight: 600;
}

.chatbot-popup-close {
    background: rgba(255, 255, 255, 0.2) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-full) !important;
    width: 32px !important;
    height: 32px !important;
    font-size: 18px !important;
    cursor: pointer !important;
    transition: background 0.2s ease !important;
}

.chatbot-popup-close:hover {
    background: rgba(255, 255, 255, 0.3) !important;
}

/* FAQ Section */
.faq-section {
    padding: 16px;
    border-bottom: 1px solid rgba(0, 0, 0, 0.06);
    background: var(--bg-light);
}

.faq-section h4 {
    margin: 0 0 12px 0;
    font-size: 0.9em;
    color: var(--text-muted);
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.faq-chip,
.faq-label,
.topic-label {
    display: inline-block;
    background: var(--bg-white) !important;
    color: var(--primary) !important;
    border: 1px solid rgba(26, 35, 126, 0.2) !important;
    border-radius: 16px !important;
    padding: 8px 14px !important;
    margin: 4px !important;
    font-size: 0.85em !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    white-space: normal !important;
    text-align: center !important;
}

.faq-chip:hover,
.faq-label:hover,
.topic-label:hover {
    background: var(--primary) !important;
    color: white !important;
    border-color: var(--primary) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 2px 8px rgba(26, 35, 126, 0.2) !important;
}

/* Chat content area */
.chatbot-popup-content {
    flex: 1;
    overflow-y: auto;
    padding: 20px;
    background: var(--bg-white);
}

/* Modal image upload */
.modal-image-upload {
    border: 2px dashed rgba(26, 35, 126, 0.2) !important;
    border-radius: var(--radius-md) !important;
    background: var(--bg-light) !important;
}

.modal-image-upload img {
    object-fit: contain !important;
    max-height: 280px !important;
    width: 100% !important;
}

/* Modal status */
.modal-status {
    font-size: 0.9em !important;
    color: var(--text-dark) !important;
    background: var(--bg-light) !important;
    border: 1px solid rgba(0, 0, 0, 0.1) !important;
    border-radius: var(--radius-sm) !important;
    padding: 8px 12px !important;
}

/* Modal upload button */
.modal-upload-btn {
    width: 100% !important;
    margin-top: 8px !important;
}

/* Upload section in popup */
.popup-upload-section {
    padding: 12px;
    background: var(--bg-light);
    border-radius: var(--radius-md);
    margin-bottom: 12px;
}

.popup-upload-section h4 {
    margin: 0 0 8px 0;
    font-size: 0.85em;
    color: var(--text-dark);
    font-weight: 600;
}

/* Chatbot in popup */
.popup-chatbot,
.modal-chatbot {
    background: var(--bg-light) !important;
    border: 1px solid rgba(0, 0, 0, 0.1) !important;
    border-radius: var(--radius-md) !important;
    min-height: 300px !important;
    padding: 12px !important;
}

.modal-chatbot .message {
    margin-bottom: 12px !important;
    padding: 10px 14px !important;
    border-radius: var(--radius-md) !important;
    line-height: 1.5 !important;
}

.modal-chatbot .message.user {
    background: rgba(26, 35, 126, 0.1) !important;
    text-align: right !important;
}

.modal-chatbot .message.bot {
    background: var(--bg-white) !important;
    text-align: left !important;
}

/* Input area in popup */
.popup-input-area,
.modal-question-input {
    margin-top: 12px !important;
}

.modal-question-input textarea,
.modal-question-input input {
    border-radius: var(--radius-md) !important;
    border: 2px solid rgba(26, 35, 126, 0.2) !important;
    padding: 12px 16px !important;
    font-size: 0.95em !important;
    background: var(--bg-white) !important;
    transition: border-color 0.2s ease !important;
}

.modal-question-input textarea:focus,
.modal-question-input input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(0, 131, 143, 0.1) !important;
    outline: none !important;
}

.popup-send-btn,
.modal-send-btn {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    font-weight: 600 !important;
    font-size: 0.95em !important;
    padding: 12px 24px !important;
    width: 100% !important;
    margin-top: 12px !important;
    transition: opacity 0.2s ease, transform 0.1s ease !important;
}

.popup-send-btn:hover,
.modal-send-btn:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

/* College website content sections */
.college-section {
    background: var(--bg-white);
    border-radius: var(--radius-lg);
    padding: 32px 24px;
    margin-bottom: 24px;
    box-shadow: var(--shadow-sm);
}

.college-section h2 {
    color: var(--primary);
    font-size: 1.8em;
    font-weight: 700;
    margin-bottom: 16px;
}

.college-section p {
    color: var(--text-dark);
    line-height: 1.7;
    margin-bottom: 12px;
}

.program-card {
    background: var(--bg-light);
    border-radius: var(--radius-md);
    padding: 20px;
    margin-bottom: 16px;
    border-left: 4px solid var(--accent);
}

.program-card h3 {
    color: var(--primary);
    font-size: 1.2em;
    margin-bottom: 8px;
}

.program-card p {
    color: var(--text-muted);
    font-size: 0.95em;
    margin: 0;
}

/* Responsive for mobile */
@media (max-width: 768px) {
    .chatbot-popup {
        width: calc(100vw - 32px) !important;
        right: 16px !important;
        bottom: 90px !important;
    }
    
    .chatbot-float-btn {
        right: 16px !important;
        bottom: 16px !important;
    }
}
"""

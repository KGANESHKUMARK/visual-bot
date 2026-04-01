"""
Modern CSS styles for Live mode - Professional floating chatbot design.
"""

LIVE_CSS = """
/* ========================================
   LIVE MODE - Modern Professional Design
   ======================================== */

/* Root variables - Modern color palette */
:root {
    --primary: #6366f1;
    --primary-dark: #4f46e5;
    --primary-light: #818cf8;
    --secondary: #8b5cf6;
    --accent: #06b6d4;
    --success: #10b981;
    --warning: #f59e0b;
    --bg-light: #f8fafc;
    --bg-white: #ffffff;
    --text-dark: #0f172a;
    --text-muted: #64748b;
    --border-color: #e2e8f0;
    --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.1);
    --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
    --shadow-lg: 0 10px 25px rgba(0, 0, 0, 0.15);
    --shadow-xl: 0 20px 40px rgba(0, 0, 0, 0.2);
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-xl: 20px;
}

/* Global container */
.live-mode-container {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    background: var(--bg-light);
    min-height: 100vh;
}

/* ========================================
   COLLEGE WEBSITE SECTIONS
   ======================================== */

.hero-section {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    color: white;
    padding: 60px 40px;
    border-radius: var(--radius-xl);
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.hero-section::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
    animation: rotate 20s linear infinite;
}

@keyframes rotate {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

.hero-section h1 {
    font-size: 2.5em;
    font-weight: 800;
    margin-bottom: 12px;
    position: relative;
    letter-spacing: -0.5px;
}

.hero-section p {
    font-size: 1.2em;
    opacity: 0.95;
    position: relative;
    max-width: 700px;
    margin: 0 auto;
    line-height: 1.7;
}

.college-section {
    background: var(--bg-white);
    border-radius: var(--radius-lg);
    padding: 40px 32px;
    margin-bottom: 32px;
    box-shadow: var(--shadow-sm);
    border: 1px solid var(--border-color);
}

.college-section h2 {
    color: var(--primary);
    font-size: 2em;
    font-weight: 700;
    margin-bottom: 20px;
}

.college-section p {
    color: var(--text-dark);
    line-height: 1.8;
    margin-bottom: 16px;
    font-size: 1.05em;
}

.program-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.05) 0%, rgba(139, 92, 246, 0.05) 100%);
    border-radius: var(--radius-md);
    padding: 24px;
    margin-bottom: 20px;
    border-left: 4px solid var(--primary);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.program-card:hover {
    transform: translateX(4px);
    box-shadow: var(--shadow-md);
}

.program-card h3 {
    color: var(--primary);
    font-size: 1.3em;
    margin-bottom: 10px;
    font-weight: 600;
}

.program-card p {
    color: var(--text-muted);
    font-size: 1em;
    margin: 0;
}

.live-footer {
    text-align: center;
    padding: 32px 20px;
    color: var(--text-muted);
    font-size: 0.9em;
    border-top: 1px solid var(--border-color);
    margin-top: 40px;
    background: var(--bg-white);
}

/* ========================================
   MODERN FLOATING CHATBOT
   ======================================== */

/* Floating button container */
.floating-chat-trigger {
    position: fixed !important;
    bottom: 30px !important;
    right: 30px !important;
    z-index: 1000 !important;
}

/* Modern floating button - Message bubble style */
#floating-chat-btn,
.chatbot-float-btn {
    position: relative !important;
    width: 60px !important;
    height: 60px !important;
    border-radius: 50% !important;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    border: none !important;
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4) !important;
    cursor: pointer !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    overflow: visible !important;
}

/* Chat icon */
#floating-chat-btn::before,
.chatbot-float-btn::before {
    content: '💬' !important;
    font-size: 28px !important;
    display: block !important;
    animation: float 3s ease-in-out infinite !important;
}

/* Notification dot */
#floating-chat-btn::after,
.chatbot-float-btn::after {
    content: '' !important;
    position: absolute !important;
    top: 8px !important;
    right: 8px !important;
    width: 12px !important;
    height: 12px !important;
    background: #ef4444 !important;
    border-radius: 50% !important;
    border: 2px solid white !important;
    animation: ping 2s cubic-bezier(0, 0, 0.2, 1) infinite !important;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}

@keyframes ping {
    0% { transform: scale(1); opacity: 1; }
    75%, 100% { transform: scale(1.5); opacity: 0; }
}

#floating-chat-btn:hover,
.chatbot-float-btn:hover {
    transform: scale(1.1) !important;
    box-shadow: 0 12px 32px rgba(99, 102, 241, 0.5) !important;
}

#floating-chat-btn:active,
.chatbot-float-btn:active {
    transform: scale(0.95) !important;
}

/* ========================================
   MODERN CHATBOT MODAL
   ======================================== */

#chatbot-modal,
.chatbot-popup {
    position: fixed !important;
    bottom: 110px !important;
    right: 30px !important;
    width: 420px !important;
    max-width: calc(100vw - 60px) !important;
    max-height: calc(100vh - 150px) !important;
    background: var(--bg-white) !important;
    border-radius: var(--radius-xl) !important;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2) !important;
    z-index: 999 !important;
    overflow: hidden !important;
    border: 1px solid rgba(99, 102, 241, 0.1) !important;
    animation: slideUp 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
    display: flex !important;
    flex-direction: column !important;
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(30px) scale(0.95);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

/* Modal header */
.chatbot-popup-header {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    color: white !important;
    padding: 20px 24px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    border-bottom: none !important;
}

.chatbot-popup-close {
    background: rgba(255, 255, 255, 0.2) !important;
    color: white !important;
    border: none !important;
    border-radius: 50% !important;
    width: 32px !important;
    height: 32px !important;
    font-size: 20px !important;
    cursor: pointer !important;
    transition: background 0.2s ease !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

.chatbot-popup-close:hover {
    background: rgba(255, 255, 255, 0.3) !important;
}

/* Modal content */
.chatbot-popup-content {
    flex: 1 !important;
    overflow-y: auto !important;
    padding: 24px !important;
    background: var(--bg-light) !important;
}

/* Scrollbar styling */
.chatbot-popup-content::-webkit-scrollbar {
    width: 6px;
}

.chatbot-popup-content::-webkit-scrollbar-track {
    background: transparent;
}

.chatbot-popup-content::-webkit-scrollbar-thumb {
    background: rgba(99, 102, 241, 0.3);
    border-radius: 3px;
}

.chatbot-popup-content::-webkit-scrollbar-thumb:hover {
    background: rgba(99, 102, 241, 0.5);
}

/* Image upload section */
.modal-image-upload {
    border: 2px dashed rgba(99, 102, 241, 0.3) !important;
    border-radius: var(--radius-md) !important;
    background: var(--bg-white) !important;
    transition: all 0.3s ease !important;
}

.modal-image-upload:hover {
    border-color: var(--primary) !important;
    background: rgba(99, 102, 241, 0.02) !important;
}

.modal-status-text {
    color: var(--text-muted) !important;
    font-size: 0.9em !important;
    padding: 8px 12px !important;
    background: rgba(99, 102, 241, 0.05) !important;
    border-radius: var(--radius-sm) !important;
    border-left: 3px solid var(--primary) !important;
    margin-top: 12px !important;
}

/* Upload button */
.modal-upload-btn {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    font-weight: 600 !important;
    padding: 12px 24px !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3) !important;
}

.modal-upload-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 16px rgba(99, 102, 241, 0.4) !important;
}

/* FAQ and topic labels */
.faq-label,
.topic-label {
    background: var(--bg-white) !important;
    color: var(--primary) !important;
    border: 1.5px solid rgba(99, 102, 241, 0.2) !important;
    border-radius: 20px !important;
    padding: 10px 16px !important;
    font-size: 0.85em !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    white-space: normal !important;
    text-align: left !important;
}

.faq-label:hover,
.topic-label:hover {
    background: var(--primary) !important;
    color: white !important;
    border-color: var(--primary) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3) !important;
}

/* Chatbot conversation */
.modal-chatbot {
    background: var(--bg-white) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: var(--radius-md) !important;
    padding: 16px !important;
}

/* Question input */
.modal-question-input textarea {
    border: 2px solid var(--border-color) !important;
    border-radius: var(--radius-md) !important;
    padding: 14px 16px !important;
    font-size: 0.95em !important;
    background: var(--bg-white) !important;
    transition: all 0.2s ease !important;
}

.modal-question-input textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1) !important;
    outline: none !important;
}

/* Send button */
.modal-send-btn {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    font-weight: 600 !important;
    padding: 14px 28px !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3) !important;
}

.modal-send-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 16px rgba(99, 102, 241, 0.4) !important;
}

/* Responsive */
@media (max-width: 768px) {
    #chatbot-modal,
    .chatbot-popup {
        width: calc(100vw - 40px) !important;
        right: 20px !important;
        bottom: 100px !important;
    }
    
    .floating-chat-trigger {
        right: 20px !important;
        bottom: 20px !important;
    }
}
"""

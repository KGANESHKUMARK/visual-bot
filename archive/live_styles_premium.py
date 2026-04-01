"""
Premium 2026 UI/UX Design - Apple/Stripe/Linear inspired
Modern floating chatbot with glassmorphism, bento grid, and kinetic effects
"""

LIVE_CSS = """
/* ========================================
   2026 PREMIUM DESIGN SYSTEM
   ======================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

:root {
    /* Premium Color Palette */
    --primary: #0066FF;
    --primary-dark: #0052CC;
    --secondary: #7C3AED;
    --accent: #06B6D4;
    --success: #10B981;
    --warning: #F59E0B;
    --error: #EF4444;
    
    /* Dark Mode (Default) */
    --bg-primary: #0A0A0A;
    --bg-secondary: #111111;
    --bg-tertiary: #1A1A1A;
    --bg-card: rgba(255, 255, 255, 0.03);
    --bg-glass: rgba(255, 255, 255, 0.05);
    
    /* Text */
    --text-primary: #FFFFFF;
    --text-secondary: rgba(255, 255, 255, 0.7);
    --text-tertiary: rgba(255, 255, 255, 0.5);
    
    /* Borders */
    --border-color: rgba(255, 255, 255, 0.1);
    --border-hover: rgba(255, 255, 255, 0.2);
    
    /* Shadows */
    --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.3);
    --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.4);
    --shadow-lg: 0 16px 48px rgba(0, 0, 0, 0.5);
    --shadow-glow: 0 0 40px rgba(0, 102, 255, 0.3);
    
    /* Radius */
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-xl: 24px;
    --radius-full: 9999px;
    
    /* Transitions */
    --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
    --transition-base: 300ms cubic-bezier(0.4, 0, 0.2, 1);
    --transition-slow: 500ms cubic-bezier(0.4, 0, 0.2, 1);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

/* ========================================
   LIVE MODE CONTAINER
   ======================================== */

.live-mode-container {
    background: var(--bg-primary);
    min-height: 100vh;
    color: var(--text-primary);
    position: relative;
    overflow-x: hidden;
}

/* Animated gradient background */
.live-mode-container::before {
    content: '';
    position: fixed;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle at 50% 50%, rgba(0, 102, 255, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(124, 58, 237, 0.08) 0%, transparent 50%);
    animation: gradientShift 20s ease infinite;
    pointer-events: none;
    z-index: 0;
}

@keyframes gradientShift {
    0%, 100% { transform: translate(0, 0) rotate(0deg); }
    50% { transform: translate(10%, 10%) rotate(180deg); }
}

/* ========================================
   HERO SECTION - Immersive
   ======================================== */

.hero-section {
    position: relative;
    padding: 120px 40px 80px;
    text-align: center;
    overflow: hidden;
    z-index: 1;
}

.hero-section h1 {
    font-size: clamp(2.5rem, 6vw, 4.5rem);
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.03em;
    margin-bottom: 24px;
    background: linear-gradient(135deg, #FFFFFF 0%, rgba(255, 255, 255, 0.7) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: fadeInUp 0.8s ease-out;
}

.hero-section p {
    font-size: clamp(1.1rem, 2vw, 1.4rem);
    color: var(--text-secondary);
    max-width: 700px;
    margin: 0 auto 40px;
    line-height: 1.7;
    animation: fadeInUp 0.8s ease-out 0.2s both;
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* ========================================
   BENTO GRID SECTIONS
   ======================================== */

.college-section {
    position: relative;
    background: var(--bg-glass);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    padding: 48px 40px;
    margin: 0 40px 32px;
    transition: all var(--transition-base);
    z-index: 1;
}

.college-section:hover {
    border-color: var(--border-hover);
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);
}

.college-section h2 {
    font-size: clamp(1.8rem, 4vw, 2.5rem);
    font-weight: 700;
    margin-bottom: 24px;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.college-section p {
    color: var(--text-secondary);
    line-height: 1.8;
    font-size: 1.05rem;
    margin-bottom: 20px;
}

/* Program Cards - Bento Style */
.program-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 32px;
    margin-bottom: 24px;
    transition: all var(--transition-base);
    position: relative;
    overflow: hidden;
}

.program-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    background: linear-gradient(180deg, var(--primary) 0%, var(--secondary) 100%);
    transform: scaleY(0);
    transition: transform var(--transition-base);
}

.program-card:hover {
    border-color: var(--border-hover);
    transform: translateX(8px);
    box-shadow: var(--shadow-md);
}

.program-card:hover::before {
    transform: scaleY(1);
}

.program-card h3 {
    font-size: 1.4rem;
    font-weight: 600;
    margin-bottom: 12px;
    color: var(--text-primary);
}

.program-card p {
    color: var(--text-tertiary);
    font-size: 1rem;
    margin: 0;
}

/* Footer */
.live-footer {
    text-align: center;
    padding: 48px 40px;
    color: var(--text-tertiary);
    font-size: 0.9rem;
    border-top: 1px solid var(--border-color);
    margin-top: 80px;
    background: var(--bg-secondary);
}

/* ========================================
   PREMIUM FLOATING CHATBOT
   ======================================== */

/* Container - Fixed bottom-right */
.floating-chat-trigger {
    position: fixed !important;
    bottom: 32px !important;
    right: 32px !important;
    z-index: 9999 !important;
}

/* Floating Button - Minimal Premium Design */
#floating-chat-btn,
.chatbot-float-btn {
    position: relative !important;
    width: 56px !important;
    height: 56px !important;
    border-radius: var(--radius-full) !important;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 8px 32px rgba(0, 102, 255, 0.4), 
                0 0 0 0 rgba(0, 102, 255, 0.4) !important;
    cursor: pointer !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    transition: all var(--transition-base) !important;
    animation: breathe 3s ease-in-out infinite !important;
}

/* Bot Icon */
#floating-chat-btn::before,
.chatbot-float-btn::before {
    content: '✨' !important;
    font-size: 24px !important;
    display: block !important;
    filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
}

@keyframes breathe {
    0%, 100% {
        box-shadow: 0 8px 32px rgba(0, 102, 255, 0.4), 
                    0 0 0 0 rgba(0, 102, 255, 0.4);
    }
    50% {
        box-shadow: 0 8px 32px rgba(0, 102, 255, 0.6), 
                    0 0 0 8px rgba(0, 102, 255, 0);
    }
}

#floating-chat-btn:hover,
.chatbot-float-btn:hover {
    transform: scale(1.05) translateY(-2px) !important;
    box-shadow: 0 12px 40px rgba(0, 102, 255, 0.5), 
                0 0 0 0 rgba(0, 102, 255, 0.4) !important;
}

#floating-chat-btn:active,
.chatbot-float-btn:active {
    transform: scale(0.98) !important;
}

/* ========================================
   PREMIUM MODAL - Apple Style
   ======================================== */

#chatbot-modal,
.chatbot-popup {
    position: fixed !important;
    bottom: 100px !important;
    right: 32px !important;
    width: 440px !important;
    max-width: calc(100vw - 64px) !important;
    max-height: calc(100vh - 140px) !important;
    background: rgba(17, 17, 17, 0.95) !important;
    backdrop-filter: blur(40px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(40px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: var(--radius-xl) !important;
    box-shadow: 0 24px 64px rgba(0, 0, 0, 0.6), 
                0 0 0 1px rgba(255, 255, 255, 0.05) !important;
    z-index: 9998 !important;
    overflow: hidden !important;
    animation: modalSlideIn 0.4s cubic-bezier(0.16, 1, 0.3, 1) !important;
    display: flex !important;
    flex-direction: column !important;
}

@keyframes modalSlideIn {
    from {
        opacity: 0;
        transform: translateY(40px) scale(0.9);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

/* Modal Header */
.chatbot-popup-header {
    background: linear-gradient(135deg, 
                rgba(0, 102, 255, 0.1) 0%, 
                rgba(124, 58, 237, 0.1) 100%) !important;
    border-bottom: 1px solid var(--border-color) !important;
    padding: 24px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}

.chatbot-popup-header h3 {
    font-size: 1.25rem !important;
    font-weight: 600 !important;
    color: var(--text-primary) !important;
    margin: 0 !important;
}

.chatbot-popup-header p {
    font-size: 0.875rem !important;
    color: var(--text-secondary) !important;
    margin: 4px 0 0 0 !important;
}

.chatbot-popup-close {
    width: 32px !important;
    height: 32px !important;
    border-radius: var(--radius-sm) !important;
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid var(--border-color) !important;
    color: var(--text-secondary) !important;
    font-size: 18px !important;
    cursor: pointer !important;
    transition: all var(--transition-fast) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

.chatbot-popup-close:hover {
    background: rgba(255, 255, 255, 0.1) !important;
    color: var(--text-primary) !important;
}

/* Modal Content */
.chatbot-popup-content {
    flex: 1 !important;
    overflow-y: auto !important;
    padding: 24px !important;
}

.chatbot-popup-content::-webkit-scrollbar {
    width: 6px;
}

.chatbot-popup-content::-webkit-scrollbar-track {
    background: transparent;
}

.chatbot-popup-content::-webkit-scrollbar-thumb {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 3px;
}

.chatbot-popup-content::-webkit-scrollbar-thumb:hover {
    background: rgba(255, 255, 255, 0.2);
}

/* Image Upload */
.modal-image-upload {
    border: 2px dashed rgba(0, 102, 255, 0.3) !important;
    border-radius: var(--radius-lg) !important;
    background: var(--bg-card) !important;
    transition: all var(--transition-base) !important;
}

.modal-image-upload:hover {
    border-color: var(--primary) !important;
    background: rgba(0, 102, 255, 0.05) !important;
}

/* Status Text */
.modal-status-text {
    color: var(--text-secondary) !important;
    font-size: 0.875rem !important;
    padding: 12px 16px !important;
    background: var(--bg-card) !important;
    border-radius: var(--radius-md) !important;
    border-left: 3px solid var(--primary) !important;
    margin-top: 12px !important;
}

/* Buttons */
.modal-upload-btn,
.modal-send-btn {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 14px 24px !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: all var(--transition-base) !important;
    box-shadow: 0 4px 16px rgba(0, 102, 255, 0.3) !important;
}

.modal-upload-btn:hover,
.modal-send-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 24px rgba(0, 102, 255, 0.4) !important;
}

.modal-upload-btn:active,
.modal-send-btn:active {
    transform: translateY(0) !important;
}

/* FAQ Labels */
.faq-label,
.topic-label {
    background: var(--bg-card) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: var(--radius-full) !important;
    padding: 10px 18px !important;
    font-size: 0.875rem !important;
    font-weight: 500 !important;
    cursor: pointer !important;
    transition: all var(--transition-fast) !important;
    white-space: nowrap !important;
}

.faq-label:hover,
.topic-label:hover {
    background: rgba(0, 102, 255, 0.1) !important;
    border-color: var(--primary) !important;
    color: var(--primary) !important;
    transform: translateY(-2px) !important;
}

/* Chatbot */
.modal-chatbot {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: var(--radius-lg) !important;
    padding: 16px !important;
}

/* Question Input */
.modal-question-input textarea {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: var(--radius-md) !important;
    color: var(--text-primary) !important;
    padding: 14px 16px !important;
    font-size: 0.95rem !important;
    transition: all var(--transition-fast) !important;
}

.modal-question-input textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(0, 102, 255, 0.1) !important;
    outline: none !important;
}

.modal-question-input textarea::placeholder {
    color: var(--text-tertiary) !important;
}

/* Responsive */
@media (max-width: 768px) {
    .hero-section {
        padding: 80px 24px 60px;
    }
    
    .college-section {
        margin: 0 24px 24px;
        padding: 32px 24px;
    }
    
    #chatbot-modal,
    .chatbot-popup {
        width: calc(100vw - 48px) !important;
        right: 24px !important;
        bottom: 80px !important;
    }
    
    .floating-chat-trigger {
        right: 24px !important;
        bottom: 24px !important;
    }
}
"""
